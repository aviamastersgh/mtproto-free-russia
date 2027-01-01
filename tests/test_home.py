import re, sys, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import home  # noqa: E402


class Home(unittest.TestCase):
    def test_only_good_links(self):
        ok = "tg://proxy?server=1.2.3.4&port=443&secret=ee0123456789abcdef"
        self.assertEqual(home.read(f"# c\n{ok}\ntg://proxy?server=<b>&port=1&secret=ee0123456789abcdef\njavascript:1\ntg://proxy?server=a.ru&port=99999&secret=ee0123456789abcdef"), [("1.2.3.4", 443, "ee0123456789abcdef")])

    def test_server_markers_and_links(self):
        t = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertEqual((t.count("<!-- STATS_START -->"), t.count("<!-- STATS_END -->")), (1, 1))
        for f in [ROOT / "README.md", *ROOT.glob("docs/*.md")]:
            for m in re.finditer(r"\]\((?!https?://|#|mailto:)([^)#]+)", f.read_text(encoding="utf-8")):
                self.assertTrue((f.parent / m[1]).exists(), f"{f.name}: {m[1]}")


if __name__ == "__main__":
    unittest.main()
