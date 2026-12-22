"""Tests for sorting_steps."""
import unittest
import sorting_steps as ss


class SortingStepsTests(unittest.TestCase):
    def test_all_algorithms(self):
        data = [5, 2, 9, 1, 5, 6]
        for fn in (ss.bubble_sort_steps, ss.insertion_sort_steps, ss.merge_sort_steps):
            result, steps = fn(data)
            self.assertEqual(result, sorted(data))
            self.assertEqual(steps[0], data)
            self.assertEqual(steps[-1], sorted(data))

    def test_does_not_mutate_input(self):
        data = [3, 1, 2]
        ss.bubble_sort_steps(data)
        self.assertEqual(data, [3, 1, 2])


if __name__ == "__main__":
    unittest.main()
