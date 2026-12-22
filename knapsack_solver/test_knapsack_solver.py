"""Tests for knapsack_solver."""
import unittest
import knapsack_solver as k


class KnapsackTests(unittest.TestCase):
    def test_optimal_solution(self):
        items = [("A", 6, 8), ("B", 2, 3), ("C", 3, 4)]
        value, chosen = k.solve_knapsack(items, 10)
        self.assertEqual(value, 12)
        self.assertEqual(chosen, ["A", "C"])

    def test_zero_capacity(self):
        self.assertEqual(k.solve_knapsack([("A", 1, 5)], 0), (0, []))


if __name__ == "__main__":
    unittest.main()
