import unittest

from delta_manifest import totals


def proposal(key, start, end):
    return {
        "id": key,
        "decision": "SUPPLEMENT",
        "delta_type": "NEW",
        "priority": "P1",
        "comparison_axis": "A",
        "estimated_word_count": 5,
        "source_word_ranges": [
            {"path": "docs/3ed/source.md", "start_line": start, "end_line": end,
             "english_prose_words": 5}
        ],
        "related_assets": {
            "images": [{"path": "docs/public/img/shared.png"}],
            "videos": [], "interactive_components": [],
        },
    }


class DeltaTotalsTest(unittest.TestCase):
    def test_adjacent_ranges_preserve_word_totals_but_shared_images_count_once(self):
        summary = totals([proposal("first", 8, 12), proposal("second", 13, 17)])
        self.assertEqual(summary["words"], 10)
        self.assertEqual(summary["images_reused"], 1)

    def test_shared_boundary_is_rejected_to_prevent_double_counting(self):
        with self.assertRaisesRegex(ValueError, "overlapping range"):
            totals([proposal("first", 8, 12), proposal("second", 12, 17)])
