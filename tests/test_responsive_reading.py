import unittest

from core.generator.utils.slide_exporter import SlideExporter


class ResponsiveReadingTests(unittest.TestCase):
    def test_pairs_and_shared_reading(self):
        lines = ["<b>인도자:</b> A", "<b>회중:</b> B", "<b>다같이:</b> C"]
        slide = {"style": "respo", "caption": "제목", "headline": "\n".join(lines)}
        result = SlideExporter().export([slide])
        self.assertEqual([s["headline"] for s in result], ["\n".join(lines[:2]), lines[2]])
        self.assertTrue(all(s["caption"] == "제목" for s in result))
        slide["style"] = "respo_single"
        self.assertEqual([s["headline"] for s in SlideExporter().export([slide])], lines)

    def test_unpaired_rows_keep_order(self):
        lines = ["회중: A", "인도자: B", "인도자: C", "회중: D", "함께: E", "인도자: F"]
        slide = {"style": "respo", "headline": "\n\n".join(lines)}
        result = SlideExporter().export([slide])
        self.assertEqual([s["headline"] for s in result], [lines[0], lines[1], "\n".join(lines[2:4]), lines[4], lines[5]])


if __name__ == "__main__":
    unittest.main()
