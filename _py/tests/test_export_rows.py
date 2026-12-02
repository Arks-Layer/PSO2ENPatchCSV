import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from export_rows import aligned_values


class ExportRowsTest(unittest.TestCase):
    def test_inserted_reordered_and_missing_values(self):
        jp = [["A#0", "甲"], ["NEW#0", "新"], ["B#0", "乙"], ["C#0", "丙"]]
        translations = [["B#0", "Beta"], ["A#0", "Alpha"], ["C#0"]]
        self.assertEqual(aligned_values(jp, translations, "item.csv"), ["Alpha", "新", "Beta", "丙"])

    def test_salon_reuses_name_only_for_the_same_part_number(self):
        old = [["No1#0", "髪"], ["No1#1", "目"], ["No2#0", "服"]]
        jp = [["No1#0", "服"], ["No1#1", "髪"], ["No1#2", "目"], ["No2#0", "服"]]
        en = [["No1#0", "Hair"], ["No1#1", "Eyes"], ["No2#0", "Clothes"]]
        with patch("export_rows.previous_layout", return_value=old):
            self.assertEqual(aligned_values(jp, en, "ui_charamake_parts.csv"),
                             ["服", "Hair", "Eyes", "Clothes"])
        with patch("export_rows.previous_layout", return_value=[]):
            self.assertEqual(aligned_values(jp, en, "ui_charamake_parts.csv"),
                             ["服", "髪", "目", "Clothes"])

    def test_conflicting_old_names_fall_back_to_japanese(self):
        old = [["No1#0", "目"], ["No1#1", "目"]]
        en = [["No1#0", "Eyes A"], ["No1#1", "Eyes B"]]
        jp = [["No1#0", "髪"], ["No1#1", "目"], ["No1#2", "目"]]
        with patch("export_rows.previous_layout", return_value=old):
            self.assertEqual(aligned_values(jp, en, "ui_charamake_parts.csv"), ["髪", "Eyes B", "目"])
