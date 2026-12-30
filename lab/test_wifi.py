import unittest
from wifi_quiz import CASES, OPTIONS, check


class WifiQuiz(unittest.TestCase):
    def test_all_categories(self):
        self.assertEqual({c.choice for c in CASES}, set(OPTIONS))
        self.assertEqual(len(CASES), 8)

    def test_correct_and_incorrect(self):
        for c in CASES:
            for letter in OPTIONS:
                self.assertEqual(check(c, " " + letter.lower()), letter == c.choice)

    def test_no_guess_from_wait(self):
        self.assertTrue(check(CASES[5], "F"))

    def test_invalid_choice(self):
        for value in ("", "AA", "0"):
            with self.assertRaises(ValueError):
                check(CASES[0], value)
