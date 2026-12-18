import unittest
from foliosift import extract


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


    def test_inline_and_entities(self):
        self.assertEqual(extract("<p>Fish &amp; <em>chips</em>.</p>"), "Fish & chips.")

    def test_short_fragment(self):
        self.assertEqual(extract("<p>Hello!</p>"), "Hello!")

    def test_hidden(self):
        self.assertEqual(extract("<p hidden>Secret</p><p>Welcome!</p>"), "Welcome!")

    def test_navigation_only(self):
        self.assertEqual(extract("<nav>Home</nav><footer>Contact</footer>"), "")

    def test_encoding(self):
        self.assertEqual(extract(b"<meta charset=windows-1252><p>caf\xe9</p>"), "caf\u00e9")

    def test_script(self):
        self.assertEqual(extract("<script>document.title = 'Hello';</script>"), "")

    def test_no_sidebar_class(self):
        html = '<body class="no-sidebar"><article><p>The first telescope launched in June.</p></article></body>'
        self.assertIn("June", extract(html))

    def test_form_can_contain_article(self):
        html = "<form><article><p>Researchers took several measurements to confirm the result.</p></article></form>"
        self.assertIn("measurements", extract(html))

    def test_repeated_paragraphs(self):
        refrain = "A line of poetry may appear twice in the same poem for emphasis."
        html = f"<article><p>{refrain}</p><p>{refrain}</p></article>"
        self.assertEqual(extract(html).count(refrain), 2)
