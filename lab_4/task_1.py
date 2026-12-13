#!/usr/bin/env python3

import unittest

class CountVowelsBasicTestCase(unittest.TestCase):
    def test_empty_string(self):
        self.assertEqual(count_vowels(""), 0)

    def test_mixed_case(self):
        self.assertEqual(count_vowels("дОрОгу ПАнкам"), 5)
        self.assertEqual(count_vowels("oH HEllo THERe"), 5)

    def test_no_vowels(self):
        self.assertEqual(count_vowels("ths strng hs n vwls n t"), 0)
        self.assertEqual(count_vowels("в тй стрк нт глснх"), 0)

    def test_other_symbols(self):
        test_string = ("12! @@@#*помидоры'''--няя кавай\n"
            "\n"
            "Пропал Ершалаим – великий город, как будто не существовал на свете.\n"
            "Все пожрала тьма, напугавшая все живое в Ершалаиме и его окрестностях.\n"
            "Странную тучу принесло с моря к концу дня, четырнадцатого дня весеннего месяца нисана.\n"
            "\n"
            "\t\"In the sweat of thy face shalt thou eat bread, till thou return unto the ground;\n"
            "\tfor out of it wast thou taken: for dust thou art, and unto dust shalt thou return.\"\n\n")
        test_string_vowel_count = 8+78+48
        self.assertTrue(isinstance(test_string, str))
        self.assertTrue(isinstance(test_string_vowel_count, int))
        self.assertEqual(count_vowels(test_string), test_string_vowel_count)
    
def count_vowels(s: str) -> int:
    vowels_latin = "aoeiu"
    vowels_cyrillic = "аеёиоуэыюя"
    count = sum(c in vowels_cyrillic+vowels_latin for c in s.lower())
    return count

if __name__ == "__main__":
    unittest.main()
