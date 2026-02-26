import hashlib
from pathlib import Path


class HashService:
    @staticmethod
    def calculate_md5(file_path: Path) -> str:
        md5_hash = hashlib.md5()

        with open(file_path, 'rb') as file:
            for chunk in iter(lambda: file.read(8192), b''):
                md5_hash.update(chunk)
    
        return md5_hash.hexdigest()
    