#!/usr/bin/env python3
"""
Converts family_tree.ged into family_tree.js so that family_tree.html
can load the family tree directly via double-click (file:///) without a web server.
"""
import json
from pathlib import Path

GED_FILE = Path(__file__).with_name("family_tree.ged")
JS_FILE = Path(__file__).with_name("family_tree.js")


def read_gedcom(path: Path, warn_on_replace: bool = True) -> str:
    raw = path.read_bytes()

    # Check UTF-16 BOM
    if raw.startswith((b"\xff\xfe", b"\xfe\xff")):
        return raw.decode("utf-16")

    # Strip UTF-8 BOM if present
    if raw.startswith(b"\xef\xbb\xbf"):
        raw = raw[3:]

    # 1st attempt: Clean UTF-8
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError:
        pass

    # 2nd attempt: UTF-8 with replacement characters for individual broken bytes (prevents crash on e.g. 0x8d)
    text = raw.decode("utf-8", errors="replace")

    if warn_on_replace and "\ufffd" in text:
        count = text.count("\ufffd")
        first_idx = text.find("\ufffd")
        snippet = text[max(0, first_idx - 30) : min(len(text), first_idx + 30)]
        print(
            f"Note: Replaced {count} invalid byte sequence(s) with '\ufffd'. "
            f"First occurrence: {snippet!r}"
        )

    return text


def main() -> None:
    if not GED_FILE.exists():
        print(f"Error: {GED_FILE.name} was not found in the same folder.")
        return

    ged_text = read_gedcom(GED_FILE)
    js_content = (
        "// Automatically generated from family_tree.ged - do not edit manually\n"
        f"window.FAMILY_TREE_GED = {json.dumps(ged_text, ensure_ascii=False)};\n"
    )
    JS_FILE.write_text(js_content, encoding="utf-8")
    print(f"Successfully generated: {JS_FILE.name} ({len(ged_text):,} characters)")


if __name__ == "__main__":
    main()
