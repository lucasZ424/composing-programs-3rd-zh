import unittest

from audit import asset_html, content_type, language, normalize_target
from upstream import Article, cached_page, compare, youtube_id


class InventoryTest(unittest.TestCase):
    def test_classification_uses_prose_and_keeps_appendix_out_of_body(self):
        kind = content_type("docs/3ed/appendix/examples.md", {}, [])[1]
        english = [{"language_text": "This example demonstrates how a function behaves."}]
        chinese = [{"language_text": "这个示例展示如何求值。"}]
        self.assertEqual(kind, "appendix")
        self.assertEqual(language(english)[0], "en")
        self.assertEqual(language(chinese)[0], "zh")

    def test_html_image_and_video_position(self):
        refs = asset_html('<p>Figure\n<img src="/img/x.png"><iframe src="https://youtu.be/vguCdBIHQmI"></iframe></p>',
                         22, "Call Expressions", 3)
        self.assertEqual([(r["line"], r["presentation"]) for r in refs], [(23, "html_img"), (23, "iframe")])
        self.assertEqual(youtube_id(refs[1]["url"]), "vguCdBIHQmI")
        self.assertEqual(normalize_target("/3ed/a", "b#list%20type"), ("/3ed/b", "list type"))

    def test_youtube_does_not_classify_channel_or_lookalike_as_video(self):
        self.assertEqual(youtube_id("https://www.youtube-nocookie.com/embed/vguCdBIHQmI"), "vguCdBIHQmI")
        self.assertIsNone(youtube_id("https://www.youtube.com/@channel"))
        self.assertIsNone(youtube_id("https://youtube.com.invalid/watch?v=vguCdBIHQmI"))

    def test_upstream_diff_counts_only_article_and_recovers_deferred_iframe(self):
        upstream = Article("https://composingprograms.com/pages/example")
        upstream.feed("""<nav><img src="/ignored.png"></nav><div class="inner-content">
        <h2 id="section">Section</h2><p>Required prose for use in the lesson.</p>
        <pre>print(1)</pre><a onclick="load('https://www.youtube.com/embed/vguCdBIHQmI')">Show</a>
        </div>""")
        page = {"code": [], "prose": [], "videos": [], "images": [], "language": "en"}
        diff = compare(page, upstream, {}, set())
        self.assertEqual(diff["upstream_counts"]["image"], 0)
        self.assertEqual(diff["upstream_counts"]["paragraph"], 1)
        self.assertEqual(diff["missing_video_ids"], ["vguCdBIHQmI"])
        self.assertEqual(diff["upstream_videos"][0]["presentation"], "deferred_iframe")

    def test_absent_network_cache_preserves_unverified_state(self):
        status, parser = cached_page("https://composingprograms.com/never-fetched-audit-test")
        self.assertEqual(status["status"], "not_fetched")
        self.assertIsNone(parser)


if __name__ == "__main__":
    unittest.main()
