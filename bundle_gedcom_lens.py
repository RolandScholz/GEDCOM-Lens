#!/usr/bin/env python3
"""
Bundles gedcom-lens.html, i18n.js, search.js, family_tree.js, world.js, countries.js, mycountries.js,
Photos/photos.js, and all linked image files from the Photos/ folder into a single
standalone HTML file (e.g., gedcom-lens_complete.html).
"""

import argparse
import base64
import json
import mimetypes
import re
from pathlib import Path


MIME_OVERRIDES = {
    ".jpg": "image/jpeg",
    ".jpeg": "image/jpeg",
    ".png": "image/png",
    ".webp": "image/webp",
    ".gif": "image/gif",
    ".svg": "image/svg+xml",
}


def guess_mime(path: Path) -> str:
    ext = path.suffix.lower()
    if ext in MIME_OVERRIDES:
        return MIME_OVERRIDES[ext]
    mt, _ = mimetypes.guess_type(str(path))
    return mt or "application/octet-stream"


def file_to_data_url(path: Path) -> str:
    mime = guess_mime(path)
    b64 = base64.b64encode(path.read_bytes()).decode("ascii")
    return f"data:{mime};base64,{b64}"


def encode_photos_folder(photos_dir: Path) -> tuple[dict[str, str], int]:
    """Encodes all images in the Photos folder as Data URLs (key: filename relative to Photos/)."""
    embedded_by_rel: dict[str, str] = {}
    if not photos_dir.is_dir():
        return embedded_by_rel, 0

    count = 0
    for file_path in sorted(photos_dir.rglob("*")):
        if not file_path.is_file():
            continue
        if file_path.name.lower() == "photos.js":
            continue
        if file_path.suffix.lower() not in MIME_OVERRIDES and not (mimetypes.guess_type(file_path.name)[0] or "").startswith("image/"):
            continue
        rel_name = file_path.relative_to(photos_dir).as_posix()
        embedded_by_rel[rel_name] = file_to_data_url(file_path)
        count += 1

    return embedded_by_rel, count


def build_bundle(src_dir: Path, out_file: Path) -> None:
    html_path = src_dir / "gedcom-lens.html"
    if not html_path.is_file():
        raise FileNotFoundError(f"gedcom-lens.html not found in: {src_dir}")

    html = html_path.read_text(encoding="utf-8")

    i18n_js = ""
    if (src_dir / "i18n.js").is_file():
        i18n_js = (src_dir / "i18n.js").read_text(encoding="utf-8")

    search_js = ""
    if (src_dir / "search.js").is_file():
        search_js = (src_dir / "search.js").read_text(encoding="utf-8")

    family_tree_js = ""
    if (src_dir / "family_tree.js").is_file():
        family_tree_js = (src_dir / "family_tree.js").read_text(encoding="utf-8")

    world_js = ""
    if (src_dir / "world.js").is_file():
        world_js = (src_dir / "world.js").read_text(encoding="utf-8")

    countries_js = ""
    if (src_dir / "countries.js").is_file():
        countries_js = (src_dir / "countries.js").read_text(encoding="utf-8")

    mycountries_js = ""
    if (src_dir / "mycountries.js").is_file():
        mycountries_js = (src_dir / "mycountries.js").read_text(encoding="utf-8")

    photos_js = ""
    photos_dir = src_dir / "Photos"
    if (photos_dir / "photos.js").is_file():
        photos_js = (photos_dir / "photos.js").read_text(encoding="utf-8")

    photo_map, photo_count = encode_photos_folder(photos_dir)

    # 1. Replace external <script src="..."> tags for i18n.js, search.js, photos.js, countries.js, mycountries.js, and family_tree.js
    script_replacements = {
        "i18n.js": i18n_js,
        "./i18n.js": i18n_js,
        "search.js": search_js,
        "./search.js": search_js,
        "Photos/photos.js": photos_js,
        "./Photos/photos.js": photos_js,
        "countries.js": countries_js,
        "./countries.js": countries_js,
        "mycountries.js": mycountries_js,
        "./mycountries.js": mycountries_js,
        "family_tree.js": family_tree_js,
        "./family_tree.js": family_tree_js,
        "world.js": world_js,
        "./world.js": world_js,
    }

    def replace_script_tag(match: re.Match) -> str:
        src = match.group(1).strip()
        if src in script_replacements:
            code = script_replacements[src]
            # Prevent premature closing of the HTML script tag
            safe_code = code.replace("</script>", "<\\/script>")
            return f"<script>\n{safe_code}\n</script>"
        return match.group(0)

    html = re.sub(
        r'<script\b[^>]*\bsrc=["\']([^"\']+)["\'][^>]*>\s*</script>',
        replace_script_tag,
        html,
        flags=re.IGNORECASE,
    )

    # 2. Inject embedded photo map and switch getPhoto(p) to use Data URLs first
    embedded_block = (
        "\n<script>\n"
        + f"window.EMBEDDED_FOTOS = {json.dumps(photo_map, ensure_ascii=False, separators=(',', ':'))};\n"
        + "</script>\n"
    )

    if "</body>" in html:
        html = html.replace("</body>", embedded_block + "</body>", 1)
    else:
        html += embedded_block

    old_get_photo = (
        "function getPhoto(p) {\n"
        "  const f = p.foto;\n"
        "  if (!f) return null;\n"
        "  if (f.img === undefined) {\n"
        "    f.img = null;\n"
        "    const im = new Image();\n"
        "    im.onload = () => { f.img = im; redraw(); relRedraw(); if (sel && sel.foto === f) showInfo(); };\n"
        "    im.onerror = () => { p.foto = null; p.t1 = null; redraw(); relRedraw(); };\n"
        "    im.src = PHOTO_DIR + '/' + f.f;\n"
        "  }\n"
        "  return f.img;\n"
        "}"
    )

    new_get_photo = (
        "function getPhoto(p) {\n"
        "  const f = p.foto;\n"
        "  if (!f) return null;\n"
        "  if (f.img === undefined) {\n"
        "    f.img = null;\n"
        "    const im = new Image();\n"
        "    im.onload = () => { f.img = im; redraw(); relRedraw(); if (sel && sel.foto === f) showInfo(); };\n"
        "    im.onerror = () => { p.foto = null; p.t1 = null; redraw(); relRedraw(); };\n"
        "    const em = window.EMBEDDED_FOTOS;\n"
        "    im.src = (em && em[f.f]) ? em[f.f] : (PHOTO_DIR + '/' + f.f);\n"
        "  }\n"
        "  return f.img;\n"
        "}"
    )

    if old_get_photo in html:
        html = html.replace(old_get_photo, new_get_photo, 1)
    else:
        html = re.sub(
            r"im\.src\s*=\s*PHOTO_DIR\s*\+\s*['\"]/['\"]\s*\+\s*f\.f\s*;",
            "const em = window.EMBEDDED_FOTOS; im.src = (em && em[f.f]) ? em[f.f] : (PHOTO_DIR + '/' + f.f);",
            html,
            count=1,
        )

    out_file.parent.mkdir(parents=True, exist_ok=True)
    out_file.write_text(html, encoding="utf-8")

    size_mb = out_file.stat().st_size / (1024 * 1024)
    print(f"Done: {out_file}")
    print(f"Embedded photos: {photo_count}")
    print(f"File size: {size_mb:.2f} MB")


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Bundles gedcom-lens.html, JS files, and photos into a single standalone HTML file."
    )
    parser.add_argument(
        "--dir",
        type=Path,
        default=Path("."),
        help="Source directory containing gedcom-lens.html, i18n.js, search.js, family_tree.js, countries.js, optional world.js, optional mycountries.js, and Photos/ (default: current directory)",
    )
    parser.add_argument(
        "--out",
        type=Path,
        default=Path("gedcom-lens_complete.html"),
        help="Output file (default: gedcom-lens_complete.html)",
    )
    args = parser.parse_args()
    build_bundle(args.dir.resolve(), args.out.resolve())


if __name__ == "__main__":
    main()
