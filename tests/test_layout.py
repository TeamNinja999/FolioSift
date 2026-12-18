import json
import subprocess
import sys
import unittest

from foliosift import extract
from foliosift.blocks import parse
from foliosift.context import rows


class LayoutTests(unittest.TestCase):
    def test_reading_order(self):
        page = "<article><p>Read <em>this text</em> first.</p><p>Now read this one.</p></article>"
        self.assertEqual(extract(page), "Read this text first.\nNow read this one.")

    def test_page_regions(self):
        page = "<nav>Home</nav><main><p>Here is a useful paragraph about volcanoes and lava.</p></main><footer>Contact us</footer>"
        self.assertEqual(extract(page), "Here is a useful paragraph about volcanoes and lava.")

    def test_compact_list(self):
        page = "<main><ul><li>Pencils</li><li>Notebooks</li><li>Pens</li></ul></main>"
        self.assertIn("Pencils\nNotebooks\nPens", extract(page))

    def test_structure_features(self):
        blocks = parse("<main><article><p>Article text.</p></article></main>")
        self.assertIn("article", blocks[0].region)
        self.assertEqual(len(next(rows(blocks))), 161)

    def test_cli_json_without_site_packages(self):
        result = subprocess.run(
            [sys.executable, "-S", "-m", "foliosift", "-", "--json"],
            input=b"<article><p>Local text.</p></article>", capture_output=True, check=True
        )
        self.assertEqual(json.loads(result.stdout), {"source": "-", "text": "Local text."})

    def test_inline_visibility(self):
        page = '<article><p style="visibility: hidden">Hidden</p><p>Visible.</p></article>'
        self.assertEqual(extract(page), "Visible.")

    def test_nested_articles(self):
        blocks = parse("<article>A<article>B</article></article><article>C</article>")
        self.assertEqual(blocks[0].owner, blocks[1].owner)
        self.assertNotEqual(blocks[1].owner, blocks[2].owner)

    def test_repeated_paragraphs(self):
        page = "<article><p>Encore.</p><p>Encore.</p></article>"
        self.assertEqual(extract(page), "Encore.\nEncore.")
