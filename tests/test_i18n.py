"""Consistency tests for i18n.js translation keys (stdlib unittest)."""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def extract_lang_block(source: str, lang: str) -> str:
    """Return the body of `  <lang>: { ... }` inside I18N."""
    m = re.search(rf"^  {lang}: \{{", source, flags=re.MULTILINE)
    if not m:
        raise AssertionError(f"Language block '{lang}' not found in i18n.js")
    start = m.end()
    depth = 1
    i = start
    in_str = None
    while i < len(source) and depth > 0:
        ch = source[i]
        if in_str:
            if ch == "\\":
                i += 2
                continue
            if ch == in_str:
                in_str = None
        else:
            if ch in ("'", '"', "`"):
                in_str = ch
            elif ch == "{":
                depth += 1
            elif ch == "}":
                depth -= 1
        i += 1
    if depth != 0:
        raise AssertionError(f"Unclosed braces in language block '{lang}'")
    return source[start : i - 1]


def extract_top_level_keys(block: str) -> tuple[set[str], dict[str, set[str]]]:
    """Extract top-level keys and nested object map keys from a JS object body."""
    keys: set[str] = set()
    nested: dict[str, set[str]] = {}
    depth = 0
    in_str = None
    current_nested = None
    i = 0
    n = len(block)

    key_re = re.compile(r"(?:^|,|\n)\s*([A-Za-z_][A-Za-z0-9_]*)\s*:")
    nested_key_re = re.compile(r"(?:^|,|\{)\s*(?:'([^']+)'|\"([^\"]+)\"|([A-Za-z_][A-Za-z0-9_]*))\s*:")

    while i < n:
        ch = block[i]
        if in_str:
            if ch == "\\":
                i += 2
                continue
            if ch == in_str:
                in_str = None
            i += 1
            continue

        if ch in ("'", '"', "`"):
            in_str = ch
            i += 1
            continue

        if depth == 0:
            m = key_re.match(block, i)
            if m:
                key = m.group(1)
                keys.add(key)
                j = m.end()
                while j < n and block[j].isspace():
                    j += 1
                if j < n and block[j] == "{":
                    current_nested = key
                    nested[key] = set()
                    depth = 1
                    i = j + 1
                    continue
                i = j
                continue
        elif depth == 1 and current_nested is not None:
            if ch == "}":
                depth = 0
                current_nested = None
                i += 1
                continue
            m = nested_key_re.match(block, i)
            if m:
                sub = m.group(1) or m.group(2) or m.group(3)
                nested[current_nested].add(sub)
                i = m.end()
                continue

        if ch == "{":
            depth += 1
        elif ch == "}":
            depth = max(0, depth - 1)
            if depth == 0:
                current_nested = None
        i += 1

    return keys, nested


class TestI18nParity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.source = (ROOT / "i18n.js").read_text(encoding="utf-8")
        cls.langs = ("de", "en", "es")
        cls.parsed = {}
        for lang in cls.langs:
            block = extract_lang_block(cls.source, lang)
            cls.parsed[lang] = extract_top_level_keys(block)

    def test_top_level_keys_match_across_languages(self):
        base_keys, _ = self.parsed["en"]
        for lang in ("de", "es"):
            keys, _ = self.parsed[lang]
            missing = sorted(base_keys - keys)
            extra = sorted(keys - base_keys)
            self.assertEqual(missing, [], f"Missing keys in '{lang}': {missing}")
            self.assertEqual(extra, [], f"Extra keys in '{lang}': {extra}")

    def test_nested_maps_match_in_structure(self):
        _, base_nested = self.parsed["en"]
        for lang in ("de", "es"):
            _, nested = self.parsed[lang]
            self.assertEqual(
                set(nested.keys()),
                set(base_nested.keys()),
                f"Nested map mismatch in '{lang}'",
            )


if __name__ == "__main__":
    unittest.main()
