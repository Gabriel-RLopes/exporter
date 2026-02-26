class HarbourSanitizer:
    INVALID_CONTROL_CHARACTERS = [
        chr(i) for i in range(0, 32)
        if i not in(9, 10, 13)
    ]

    @staticmethod
    def sanitize(content: str) -> str:
        for invalid_char in HarbourSanitizer.INVALID_CONTROL_CHARACTERS:
            content = content.replace(invalid_char,'')
        return content
