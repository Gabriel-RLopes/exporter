from dataclasses import dataclass


@dataclass
class NormalizationRuleSet:
    remove_accents: bool
    replace_typographic_quotes: bool
    remove_windows_invalid_chars: bool
    normalize_whitespaces: bool
    convert_tabs_to_spaces: bool
    harbour_safe_mode: bool
    ultra_performace_mode: bool


FILE_RULES_MAP = {
    '.prg': NormalizationRuleSet(
        remove_accents=True,
        replace_typographic_quotes=True,
        remove_windows_invalid_chars=False,
        normalize_whitespaces=False,
        convert_tabs_to_spaces=False,
        harbour_safe_mode=True,
        ultra_performace_mode=True
    ),
    '.txt': NormalizationRuleSet(
        remove_accents=True,
        replace_typographic_quotes=True,
        remove_windows_invalid_chars=False,
        normalize_whitespaces=True,
        convert_tabs_to_spaces=False,
        harbour_safe_mode=False,
        ultra_performace_mode=False
    )
}