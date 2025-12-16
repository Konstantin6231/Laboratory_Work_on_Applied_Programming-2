import unittest
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from tandem_words_simple import TandemWordsFinder


class TestTandemWordsFinder(unittest.TestCase):
    def setUp(self):
        self.finder = TandemWordsFinder()
    
    def test_correct_words(self):
        test_cases = [
            ('куку', True),
            ('бомбом', True),
            ('чикчик', True),
        ]
        
        for word, expected in test_cases:
            with self.subTest(word=word):
                self.assertEqual(self.finder.analyze_word(word), expected)
    
    def test_incorrect_words(self):
        test_cases = [
            ('слово', False),
            ('тандем', False),
            ('кот', False),
        ]
        
        for word, expected in test_cases:
            with self.subTest(word=word):
                self.assertEqual(self.finder.analyze_word(word), expected)
    
    def test_find_in_text(self):
        text = "куку бомбом слово"
        results = self.finder.find_in_text(text)
        
        found_words = [word for word, _ in results]
        self.assertIn('куку', found_words)
        self.assertIn('бомбом', found_words)
        self.assertNotIn('слово', found_words)


if __name__ == '__main__':
    unittest.main()