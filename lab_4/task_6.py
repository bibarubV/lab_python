#!/usr/bin/env python3

import unittest

def compress_string(s: str) -> str: # rle
    out = ""
    prev_letter = None
    prev_letter_count = None
    for c in s:
        if c != prev_letter:
            if prev_letter:
                out += prev_letter + str(prev_letter_count)
            prev_letter = c
            prev_letter_count = 1
        else:
            prev_letter_count += 1
    if prev_letter:
        out += prev_letter + str(prev_letter_count)
    return out if len(out) < len(s) else s

def is_compressed_string(s: str) -> bool: # purely heuristic
    return len(s)%2 == 0 and all(c.isascii() and c.isdigit() for c in s[1::2])

def decompress_string(s: str) -> str:
    if not is_compressed_string(s):
        raise ValueError("not compressed string")
    out = ""
    for i in range(0, len(s), 2):
        out += s[i]*int(s[i+1])
    return out

class CompressStringBasicTestCase(unittest.TestCase):
    def test_repetitions(self):
        self.assertEqual(compress_string("aabcccccaaa"), "a2b1c5a3")
        self.assertEqual(compress_string("я" * 12), "я12")
        self.assertEqual(compress_string("aaaacccckkkkkeeeeeeeБББББ"), "a4c4k5e7Б5")

    def test_rle_unsuccessful_long(self):
        test_str = "abcdотчисление"
        self.assertEqual(compress_string(test_str), test_str)

    def test_rle_unsuccessful_short(self):
        self.assertEqual(compress_string("a"), "a")
        self.assertEqual(compress_string("aabb"), "aabb")

    def test_empty_string(self):
        self.assertEqual(compress_string(""), "")

if __name__ == "__main__":
    unittest.main()
