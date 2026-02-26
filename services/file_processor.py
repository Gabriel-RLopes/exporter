import shutil
import logging
from pathlib import Path

from services.hash_service import HashService
from services.filter_service import FilterService
from utils.content_normalizer import ContentNormalizer
from utils.encoding_detector import EncodingDetector
from services.cache_service import CacheService


class FileProcessor:
    def __init__(
            self,
            filename_filters: list[str],
            copy_only_extensions: list[str],
            force_reload: bool,
            enable_md5_validation: bool
    ) -> None:
        
        self.filter_service = FilterService(
            filename_filters=filename_filters,
            copy_only_extensions=copy_only_extensions
        )

        self.hash_service = HashService()
        self.force_reload = force_reload
        self.enable_md5_validation = enable_md5_validation

        self.content_normalizer = ContentNormalizer(
            remove_accents=True,
            replace_special_characters=True,
            remove_windows_invalid_chars=False,
            normalize_whitespace=False,
            convert_tabs_to_spaces=False
        )
        self.encoding_detector = EncodingDetector()
        self.content_normalizer = ContentNormalizer()
        self.cache_service = CacheService()

    def process_file(
            self,
            source_file_path: Path,
            source_root_directory: Path,
            destination_root_directory: Path
    ) -> None:
        
        if not self.filter_service.should_process_file(source_file_path.name):
            return
        
        relative_file_path = source_file_path.relative_to(source_root_directory)
        destination_file_path = destination_root_directory/relative_file_path
        destination_file_path.parent.mkdir(parents=True, exist_ok=True)

        if not self._should_overwrite_file(source_file_path, destination_file_path):
            return

        try:
            if self.filter_service.should_copy_without_transformation(source_file_path.name):
                shutil.copy2(source_file_path, destination_file_path)
            else:
                self._transform_and_write_file(
                    source_file_path,
                    destination_file_path
                )

            logging.info(f'Arquivo esportado: {destination_file_path}')

            file_hash = self.hash_service.calculate_md5(source_file_path)
            self.cache_service.update_cache(
                str(source_file_path),
                source_file_path.stat().st_mtime,
                file_hash
            )

        except Exception as processing_error:
            logging.error(
                f'Erro ao processar arquivo {source_file_path}: {processing_error}'
            )

    def _should_overwrite_file(
        self,
        source_file_path: Path,
        destination_file_path: Path
    ) -> bool:
        
        if not destination_file_path.exists():
            return True
        
        if self.force_reload:
            return True
        
        if self.enable_md5_validation:
            source_hash = self.hash_service.calculate_md5(source_file_path)
            destination_hash = self.hash_service.calculate_md5(destination_file_path)
            return source_hash != destination_hash
        
        source_mtime = source_file_path.stat().st_mtime
        cached_entry =self.cache_service.get_cached_entry(str(source_file_path))

        if not cached_entry:
            return True
        
        cached_mtime, _ = cached_entry

        if cached_mtime != source_mtime:
            return True

        return source_file_path.stat().st_mtime > destination_file_path.stat().st_mtime
    
    def _transform_and_write_file(
            self,
            source_file_path: Path,
            destination_file_path: Path
    ) -> None:
        
        with open(source_file_path, 'rb') as source_file:
            file_content = source_file.read()

        detected_encoding = self.encoding_detector.detect(file_content)
        decoded_content = file_content.decode(detected_encoding, errors='ignore')
        normalized_content = self.content_normalizer.normalize( source_file_path.suffix, decoded_content)

        with open(destination_file_path, 'w', encoding='cp1252') as destination_file:
            destination_file.write(normalized_content)
