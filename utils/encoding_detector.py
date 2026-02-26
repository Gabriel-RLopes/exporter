from typing import Optional
import chardet


class EncodingDetector:
    COMMON_ENCODINGS_PRIORITY = [
        'cp1252',
        'utf-8',
        'uti-8-sig',
        'latin-1'
    ]

    @staticmethod
    def detect(file_bytes: bytes) -> str:
        try:
            file_bytes.decode('cp1252')
            return 'cp1252'
        except UnicodeDecodeError:
            pass

        try:

            result = chardet.detect(file_bytes)
            if result and result.get('encoding'):
                return result['encoding']
        except ImportError:
            pass

        for encoding in EncodingDetector.COMMON_ENCODINGS_PRIORITY:
            try:
                file_bytes.decode(encoding)
                return encoding
            except Exception:
                continue

        return 'latin-1'
