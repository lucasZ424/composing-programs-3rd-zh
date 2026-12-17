"""Check that the bilingual appendix reproduces the selected source code."""

import re
from pathlib import Path
import unittest

from appendix_translation_review import CONTEXT, generate

FENCES = re.compile(r"^```gleam\n(.*?)^```$", re.M | re.S)
SOURCE = Path("docs/3ed/3/functional-programming.md")
CONTENT = Path("content/classic-additions")


class AppendixExamplesTest(unittest.TestCase):
    def test_gleam_code_is_identical_to_the_author_examples_in_both_languages(self):
        originals = set(FENCES.findall(SOURCE.read_text(encoding="utf-8")))
        total = 0
        for key in CONTEXT:
            english = FENCES.findall((CONTENT / f"{key}.en.md").read_text(encoding="utf-8"))
            chinese = FENCES.findall((CONTENT / f"{key}.zh.md").read_text(encoding="utf-8"))
            self.assertEqual(english, chinese, key)
            self.assertTrue(set(english) <= originals, key)
            total += len(english)
        self.assertEqual(total, 11)

    def test_review_includes_the_final_bilingual_fragments(self):
        report = generate()
        for key in CONTEXT:
            for language in ("en", "zh"):
                content = (CONTENT / f"{key}.{language}.md").read_text(encoding="utf-8")
                self.assertIn(content.strip(), report)
