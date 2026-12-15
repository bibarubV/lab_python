#!/usr/bin/env python3

from math import isqrt

import unittest

def is_prime(n: int) -> bool:
    if n <= 1:
        return False
    if n == 2 or n == 3:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False

    boundary = isqrt(n)
    for i in range(5, boundary+1, 6):
        if n % i == 0 or n % (i+2) == 0:
            return False
    return True

class IsPrimeBasicTestCase(unittest.TestCase):
    def test_edge_cases(self):
        self.assertFalse(is_prime(-9))
        self.assertFalse(is_prime(0))
        self.assertFalse(is_prime(1))
        self.assertTrue(is_prime(2))
        self.assertTrue(is_prime(3))

    def test_prime(self):
        self.assertTrue(is_prime(5))
        self.assertTrue(is_prime(7))
        self.assertTrue(is_prime(11))
        self.assertTrue(is_prime(67))
        self.assertTrue(is_prime(3217))
        self.assertTrue(is_prime(7649))
        self.assertTrue(is_prime(17839))

    def test_composite(self):
        self.assertFalse(is_prime(6))
        self.assertFalse(is_prime(10))
        self.assertFalse(is_prime(25))
        self.assertFalse(is_prime(49))
        self.assertFalse(is_prime(64))
        self.assertFalse(is_prime(69))
        self.assertFalse(is_prime(143))
        self.assertFalse(is_prime(2012))

if __name__ == "__main__":
    unittest.main()
