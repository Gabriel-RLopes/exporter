import unicodedata

from utils.harbour_sanitizer import HarbourSanitizer
from utils.normalization_rules import FILE_RULES_MAP, NormalizationRuleSet


class ContentNormalizer:

    TYPOGRAPHIC_QUOTES_TRANSLATION = {
        ord("“"): '"',
        ord("”"): '"',
        ord("‘"): "'",
        ord("’"): "'",
        ord("–"): "-",
        ord("—"): "-",
        ord("…"): "...",
    }

    def normalize(self, file_extension: str, decoded_content: str) -> str:

        rule_set: NormalizationRuleSet = FILE_RULES_MAP.get(
            file_extension.lower()
        )

        if not rule_set:
            return decoded_content
        
        content = decoded_content
        content = unicodedata.normalize('NFKC', content)

        if rule_set.replace_typographic_quotes:
            content = content.translate(self.TYPOGRAPHIC_QUOTES_TRANSLATION)

        if rule_set.remove_accents:
            content = self._remove_accents(content)

        if rule_set.harbour_safe_mode:
            content = HarbourSanitizer.sanitize(content)

        if rule_set.normalize_whitespaces:
            content = self._collapse_spaces(content)

    
    @staticmethod
    def _remove_accents(text_content: str) -> str:
        decomposed_text = unicodedata.normalize('NFD', text_content)

        filtered_characters = [
            character
            for character in decomposed_text
            if unicodedata.category(character) != 'Mn'
        ]

        return ''.join(filtered_characters)
    
    @staticmethod
    def _collapse_spaces(text_content: str)->str:
        result = []
        last_was_space = False

        for char in text_content:
            if char == ' ':
                if not last_was_space:
                    result.append(char)
                last_was_space = True
            else:
                result.append(char)
                last_was_space=False

        return ''.join(result)