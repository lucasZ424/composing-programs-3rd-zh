from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from classic_html import Document, legacy_trace
from import_classic import write_page


class ClassicImportTest(unittest.TestCase):
    def test_tracks_only_article_nodes_and_preserves_html_code_text(self):
        doc = Document('<div class="inner-content"><pre><span>&gt;&gt;&gt;</span> 1\n1</pre></div>'
                       '<footer>Author and license</footer>')
        article = next(n for n in doc.root.nodes("div") if n.has_class("inner-content"))
        self.assertEqual(next(article.nodes("pre")).text(), ">>> 1\n1")
        self.assertEqual(list(article.nodes("footer")), [])

    def test_represents_recorded_bindings_output_and_reference(self):
        data = {"code": "print(xs)", "trace": [{
            "event": "return", "line": 1, "ordered_globals": ["xs"],
            "globals": {"xs": ["REF", 2]}, "heap": {"2": ["LIST", 1]},
            "stdout": "[1]\n",
        }]}
        step = legacy_trace(data)["steps"][0]
        self.assertEqual(step["frames"][0]["locals"], [["xs", {"ref": "2"}]])
        self.assertEqual(step["heap"]["2"], {"type": "list", "items": [1]})
        self.assertEqual(step["stdout"], "[1]\n")

    def test_reimport_protects_a_manually_edited_page(self):
        with TemporaryDirectory(dir=".") as workspace:
            path = Path(workspace) / "section.md"
            source = "---\ntitle: Sample\n---\n\nOriginal.\n"
            with patch("import_classic.subprocess.run", side_effect=lambda *a, **k: SimpleNamespace(stdout=k["input"])):
                self.assertEqual(write_page(path, source, "bun"), "written")
                self.assertEqual(write_page(path, source, "bun"), "unchanged")
                path.write_text(path.read_text(encoding="utf-8").replace("Original.", "Reviewed."), encoding="utf-8")
                with self.assertRaisesRegex(ValueError, "preserve it"):
                    write_page(path, source, "bun", replace_generated=True)
                self.assertIn("Reviewed.", path.read_text(encoding="utf-8"))
