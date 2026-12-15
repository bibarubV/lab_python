#!/usr/bin/env python3

import unittest

alphabet = frozenset("абвгдеёжзийклмнопрстуфхцчшщъыьэюя")

def is_pangram(s: str) -> bool:
    return alphabet.issubset(s.lower())
