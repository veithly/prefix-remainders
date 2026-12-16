import random
import unittest
from math import factorial, prod
from prefix_remainders import prefix_remainders as solve


class PrefixTest(unittest.TestCase):
    def test_parity_of_inputs(self):
        self.assertEqual(solve([], []), [])
        self.assertEqual(solve([], [(0, 5), (0, 4), (0, 1)]), [1, 1, 0])
        self.assertEqual(solve([-3], [(1, 8), (1, 8), (1, 12)]), [5, 5, 9])
        self.assertEqual(solve([0, -3], [(0, 3), (2, 7)], initial=-1), [2, 0])

    def test_sparse_and_dense(self):
        stops = [0, 100, 300, 311, 5000, 4123]
        Q = [(stop, (1 << 137) + 3 + i) for i, stop in enumerate(stops)]
        self.assertEqual(solve(range(1, 5001), Q), [factorial(n) % m for n, m in Q])
        A = range(-9, 90)
        Q = [(j, j % 8 + 1) for j in range(len(A) + 1)]
        self.assertEqual(solve(A, Q), [prod(A[:j]) % m for j, m in Q])

    def test_shared_nonunit_factor(self):
        self.assertEqual(solve([9, 12, 25], [(2, 6), (3, 36), (1, 12)]), [0, 0, 9])

    def test_reference(self):
        rng = random.Random(517)
        for _ in range(3000):
            A = [rng.randint(-999, 999) for _ in range(rng.randrange(90))]
            Q = [(rng.randrange(len(A) + 1), rng.randrange(1, 500))
                 for _ in range(rng.randrange(50))]
            init = rng.randint(-60, 60)
            actual = solve(iter(A), iter(Q), initial=init)
            expected = [init * prod(A[:n]) % m for n, m in Q]
            self.assertEqual(actual, expected)

    def test_bad(self):
        for q in [[(-1, 2)], [(4, 1)], [(0, 0)], [(3, -1)]]:
            with self.assertRaises(ValueError):
                solve([1, 2, 3], q)
        for a, q in [([False], []), ([1.0], []), ([], [(0, True)]), ([], [(0., 3)])]:
            with self.assertRaises(TypeError):
                solve(a, q)


if __name__ == "__main__":
    unittest.main()
