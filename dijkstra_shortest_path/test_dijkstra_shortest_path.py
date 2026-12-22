"""Tests for dijkstra_shortest_path."""
import unittest
import dijkstra_shortest_path as d


class DijkstraTests(unittest.TestCase):
    def test_shortest_path(self):
        g = d.build_graph([("A", "B", 4), ("B", "C", 2), ("A", "C", 9)])
        cost, path = d.shortest_path(g, "A", "C")
        self.assertEqual(path, ["A", "B", "C"])
        self.assertEqual(cost, 6)

    def test_unreachable(self):
        g = d.build_graph([("A", "B", 1), ("C", "D", 1)])
        cost, path = d.shortest_path(g, "A", "D")
        self.assertIsNone(cost)
        self.assertEqual(path, [])


if __name__ == "__main__":
    unittest.main()
