import unittest
from foliosift import combine, extract


class ExtractionTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(extract(b""), "")

    def test_article(self):
        html = """<nav>Account settings</nav><article><p>The telescope
        recorded a new signal from the distant galaxy on Friday.</p>
        <p>The signal lasted several minutes before fading.</p></article>
        <script>alert('tracking')</script>"""
        text = extract(html)
        self.assertIn("new signal", text)
        self.assertNotIn("Account settings", text)
        self.assertNotIn("tracking", text)

    def test_arabic(self):
        self.assertIn("القمر", extract("<article><p>ظهر القمر فوق المدينة بعد غروب الشمس.</p></article>"))

    def test_alignment(self):
        self.assertEqual(combine("A\nB", "A\nMiddle\nB"), "A\nMiddle\nB")
