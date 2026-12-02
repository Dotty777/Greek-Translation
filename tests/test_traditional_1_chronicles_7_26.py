"""The Traditional English data and chapter must render the selected Saints Greek."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
ENGLISH = ROOT / 'Saints-English-OT' / 'II-Judgement'
GREEK = ROOT / 'Saints-Greek-Critical-Text' / '02_Judgement' / '13_1_Chronicles'
READING = 'To Laddan his son, the sons of Amioueid, the sons of Eleimasai,'


class ChroniclesSourceTest(unittest.TestCase):
    def test_traditional_publications_follow_the_selected_greek(self):
        source = json.loads((GREEK / '13_1_Chronicles_07_Critical_Text.json').read_text())
        verse = next(row for row in source['verses'] if row['verse'] == 26)
        self.assertEqual(verse['critical_text'],
                         'τῷ Λαδδὰν υἱῷ αὐτοῦ υἱοὶ Ἀμιουείδ, υἱοὶ Ἐλειμασαί,')

        book = json.loads((ENGLISH / 'json' / '13-1-chronicles.json').read_text())
        self.assertEqual(book['verses']['7:26'], READING)
        chapter = (ENGLISH / 'markdown' / '13-1-chronicles' / 'chapter-07.md').read_text()
        self.assertEqual([line for line in chapter.splitlines() if line.startswith('**7:26** ')],
                         ['**7:26** ' + READING])


if __name__ == '__main__':
    unittest.main()
