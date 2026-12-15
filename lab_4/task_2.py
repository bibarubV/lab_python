#!/usr/bin/env python3

import unittest

def find_common_elements(a: list, b: list) -> list:
    # можно конечно и без множеств но так лучше на больших списках;
    # полагаю что "порядок первого появления" смотрим по первому списку
    b_set = set(b)
    seen = set()
    out = []

    for t in a:
        if t in b_set and t not in seen:
            seen.add(t)
            out.append(t)

    return out

class FindCommonElementsBasicTestCase(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(find_common_elements([0, 1, 2, 3, 4], [2, 8, 4, 5]), [2, 4])
        self.assertEqual(find_common_elements([0, 1, 2, 3, 4], [4, 8, 2, 5]), [2, 4])
        self.assertEqual(find_common_elements([4, 3, 2, 1, 0], [2, 8, 4, 5]), [4, 2])
        self.assertEqual(find_common_elements([8, 800, 555, 35], [8, 800, 31, 44, 42]), [8, 800])
        self.assertEqual(find_common_elements(list("госпиталь"), list("свекла")), ["с", "а", "л"])

    def test_no_common(self):
        self.assertEqual(find_common_elements([0, 2, 4, 6, 8], [1, 3, 5, 7]), [])
        self.assertEqual(find_common_elements([1000, 993, 986, 979, 972, 965], [67, 69, 1337, 228]), [])
        self.assertEqual(find_common_elements(list("кот"), list("мяу")), [])

    def test_empty(self):
        self.assertEqual(find_common_elements([], list("тверь")), [])
        self.assertEqual(find_common_elements(list("кровля"), []), [])
        self.assertEqual(find_common_elements([], []), [])

    def test_duplicates(self):
        self.assertEqual(find_common_elements(list("костя приставко"), list("металлоспасатель")), ["о", "с", "т", "п", "а"])
        self.assertEqual(find_common_elements([42, 42, 42, 42], [7, 9, 9, 1, 420, 42]), [42])

    def test_extra(self):
        self.assertEqual(find_common_elements(["егор летов", 2008, "помидоры", "карлсон"], ["карлсон", 2008]), [2008, "карлсон"])

if __name__ == "__main__":
    unittest.main()
