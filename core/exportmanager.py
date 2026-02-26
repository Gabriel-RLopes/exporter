from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

from services.file_processor import FileProcessor


class ExportManager:

    def __init__(
            self,
            source_directories: list[Path],
            destination_directories: list[Path],
            finename_filters: list[str],
            copy_only_extensions: list[str],
            force_reload: bool,
            enable_md5_validation: bool,
            max_worker_threads: int
    ) -> None:
        
        self.source_directories = source_directories
        self.destinations_directories = destination_directories
        self.filename_filters = self.filename_filters
        self.copy_only_extensions = copy_only_extensions
        self.force_reload = force_reload
        self.enable_md5_validation = enable_md5_validation
        self.max_worker_threads= max_worker_threads

        self.file_processor = FileProcessor(
            filename_filters=self.filename_filters,
            copy_only_extensions=self.copy_only_extensions,
            force_reload=self.force_reload,
            enable_md5_validation=self.enable_md5_validation
        )

    def execute_export(self) -> None:
        for destination_directory in self.destinations_directories:
            destination_directory.mkdir(parents=True, exist_ok=True)

            for source_directory in self.source_directories:
                self._export_single_source(
                    source_directory,
                    destination_directory
                )

    def _export_single_source(
            self,
            source_directory: Path,
            destination_directory: Path
    ) -> None:
        
        source_files = [
            file_path
            for file_path in source_directory.rglob('*')
            if file_path.is_file()
        ]

        with ThreadPoolExecutor(max_workers=self.max_worker_threads) as executor:
            for source_file_path in source_files:
                executor.submit(
                    self.file_processor.process_file,
                    source_file_path,
                    source_directory,
                    destination_directory
                )
    