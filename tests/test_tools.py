"""Unit tests for the Python helper scripts (stdlib unittest, no external deps)."""

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import bundle_family_tree as bundler
import download_photos as dp
import ged_to_js as g2j


class TestGedToJs(unittest.TestCase):
    def test_read_utf8_and_strip_bom(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sample.ged"
            p.write_bytes(b"\xef\xbb\xbf0 HEAD\n1 CHAR UTF-8\n")
            self.assertEqual(g2j.read_gedcom(p), "0 HEAD\n1 CHAR UTF-8\n")

    def test_read_utf16_le_bom(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "utf16.ged"
            p.write_bytes("0 HEAD\n1 NAME Müller\n".encode("utf-16"))
            self.assertIn("Müller", g2j.read_gedcom(p))

    def test_invalid_utf8_bytes_replaced(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "bad.ged"
            p.write_bytes(b"0 HEAD\n1 NOTE ok\x8dmore\n")
            text = g2j.read_gedcom(p, warn_on_replace=False)
            self.assertIn("\ufffd", text)
            self.assertIn("ok", text)
            self.assertIn("more", text)

    def test_sample_gedcom_10000_smoke(self):
        sample = ROOT / "tests" / "sample_family_tree_10000.ged"
        if not sample.is_file():
            self.skipTest("sample_family_tree_10000.ged not generated")
        text = g2j.read_gedcom(sample, warn_on_replace=False)
        self.assertNotIn("\ufffd", text)
        self.assertEqual(
            sum(1 for line in text.splitlines() if line.endswith(" INDI")),
            10000,
        )
        self.assertTrue(text.rstrip().endswith("0 TRLR"))


class TestDownloadPhotos(unittest.TestCase):
    def test_select_photos_conc_and_prim(self):
        lines = [
            "0 @I1@ INDI",
            "1 OBJE",
            "2 FILE https://example.com/a_",
            "3 CONC part2.jpg",
            "2 _PRIM Y",
            "2 _FILESIZE 1234",
            "0 @I2@ INDI",
            "1 OBJE",
            "2 FILE https://example.com/crop.jpg",
            "2 _PERSONALPHOTO Y",
            "2 _POSITION 10 20 110 140",
        ]
        res = dp.select_photos(lines)
        self.assertEqual(
            res["@I1@"],
            {"url": "https://example.com/a_part2.jpg", "crop": None, "size": 1234},
        )
        self.assertEqual(
            res["@I2@"],
            {
                "url": "https://example.com/crop.jpg",
                "crop": [10, 20, 110, 140],
                "size": 0,
            },
        )

    def test_select_photos_ignores_non_http(self):
        lines = [
            "0 @I1@ INDI",
            "1 OBJE",
            "2 FILE C:\\local\\photo.jpg",
            "2 _PRIM Y",
        ]
        self.assertEqual(dp.select_photos(lines), {})

    def test_make_filename(self):
        self.assertEqual(
            dp.make_filename("@I42@", "https://example.com/x.png?tok=1"),
            "I42.png",
        )
        self.assertEqual(
            dp.make_filename("@I42@", "https://example.com/x.png?tok=1", as_jpg=True),
            "I42.jpg",
        )


class TestBundleFamilyTree(unittest.TestCase):
    def _write_minimal_site(self, root: Path, include_mycountries: bool) -> None:
        html = (
            "<!DOCTYPE html><html><body>\n"
            '<script src="Photos/photos.js"></script>\n'
            '<script src="countries.js"></script>\n'
            '<script src="mycountries.js"></script>\n'
            '<script src="i18n.js"></script>\n'
            '<script src="family_tree.js"></script>\n'
            "<script>\n"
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
            "}\n"
            "</script>\n"
            "</body></html>\n"
        )
        (root / "gedcom-lens.html").write_text(html, encoding="utf-8")
        (root / "i18n.js").write_text("const I18N = {};", encoding="utf-8")
        (root / "family_tree.js").write_text(
            'window.FAMILY_TREE_GED = "0 HEAD\\n";', encoding="utf-8"
        )
        (root / "countries.js").write_text(
            "window.COUNTRIES_TEXT = `[Countries]\nGermany = deutschland`;",
            encoding="utf-8",
        )
        if include_mycountries:
            (root / "mycountries.js").write_text(
                "window.MY_COUNTRIES_TEXT = `[Regions]\nGermany = paderborn`; // </script>",
                encoding="utf-8",
            )
        photos = root / "Photos"
        photos.mkdir()
        (photos / "photos.js").write_text("window.FOTOS = {};", encoding="utf-8")
        (photos / "I1.jpg").write_bytes(b"\xff\xd8\xff\xe0dummy")

    def test_bundle_inlines_countries_and_mycountries_and_escapes_script(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "src"
            src.mkdir()
            out = Path(tmp) / "out.html"
            self._write_minimal_site(src, include_mycountries=True)

            bundler.build_bundle(src, out)
            content = out.read_text(encoding="utf-8")

            self.assertNotIn('<script src="countries.js"></script>', content)
            self.assertNotIn('<script src="mycountries.js"></script>', content)
            self.assertIn("window.COUNTRIES_TEXT", content)
            self.assertIn("window.MY_COUNTRIES_TEXT", content)
            self.assertIn("paderborn", content)
            self.assertIn("<\\/script>", content)
            self.assertIn("window.EMBEDDED_FOTOS", content)
            self.assertIn("data:image/jpeg;base64,", content)

    def test_bundle_without_mycountries_leaves_no_external_tag(self):
        with tempfile.TemporaryDirectory() as tmp:
            src = Path(tmp) / "src"
            src.mkdir()
            out = Path(tmp) / "out.html"
            self._write_minimal_site(src, include_mycountries=False)

            bundler.build_bundle(src, out)
            content = out.read_text(encoding="utf-8")

            self.assertNotIn('<script src="mycountries.js"></script>', content)
            self.assertIn("window.COUNTRIES_TEXT", content)
            self.assertNotIn("window.MY_COUNTRIES_TEXT", content)


if __name__ == "__main__":
    unittest.main()
