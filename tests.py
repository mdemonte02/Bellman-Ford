import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from graph import read_graph
from bellman_ford import bellman_ford, reconstruct_path


GRAPHS = Path(__file__).parent / "graphs"


class TestBellmanFord(unittest.TestCase):

    def test_simple(self):
        nodes, edges = read_graph(GRAPHS / "graphe_simple.txt")
        distances, predecessors, cycle = bellman_ford(nodes, edges, "A")

        self.assertFalse(cycle)
        self.assertEqual(distances["B"], 3)
        self.assertEqual(distances["C"], 2)
        self.assertEqual(distances["D"], 8)
        self.assertEqual(distances["E"], 10)

        path = reconstruct_path(predecessors, "A", "E")
        self.assertEqual(path, ["A", "C", "B", "D", "E"])

    def test_negative_weights(self):
        nodes, edges = read_graph(GRAPHS / "graphe_negatif.txt")
        distances, predecessors, cycle = bellman_ford(nodes, edges, "A")

        self.assertFalse(cycle)
        self.assertEqual(distances["B"], 4)
        self.assertEqual(distances["C"], 1)
        self.assertEqual(distances["D"], 4)

        path = reconstruct_path(predecessors, "A", "D")
        self.assertEqual(path, ["A", "B", "C", "D"])

    def test_negative_cycle(self):
        nodes, edges = read_graph(GRAPHS / "graphe_cycle.txt")
        distances, predecessors, cycle = bellman_ford(nodes, edges, "A")

        self.assertTrue(cycle)

    def test_unreachable_nodes(self):
        nodes, edges = read_graph(GRAPHS / "graphe_deconnecte.txt")
        distances, predecessors, cycle = bellman_ford(nodes, edges, "A")

        self.assertFalse(cycle)
        self.assertEqual(distances["D"], float("inf"))
        self.assertEqual(distances["E"], float("inf"))
        self.assertEqual(distances["F"], float("inf"))
        self.assertEqual(reconstruct_path(predecessors, "A", "E"), [])

    def test_invalid_source(self):
        nodes, edges = read_graph(GRAPHS / "graphe_simple.txt")

        with self.assertRaises(ValueError):
            bellman_ford(nodes, edges, "Z")

    def test_empty_graph(self):
        with TemporaryDirectory() as folder:
            filename = Path(folder) / "empty.txt"
            filename.write_text("")

            with self.assertRaises(ValueError):
                read_graph(filename)

    def test_invalid_format(self):
        with TemporaryDirectory() as folder:
            filename = Path(folder) / "invalid.txt"
            filename.write_text("A B")

            with self.assertRaises(ValueError):
                read_graph(filename)

    def test_invalid_weight(self):
        with TemporaryDirectory() as folder:
            filename = Path(folder) / "invalid.txt"
            filename.write_text("A B abc")

            with self.assertRaises(ValueError):
                read_graph(filename)

    def test_missing_file(self):
        with TemporaryDirectory() as folder:
            with self.assertRaises(FileNotFoundError):
                read_graph(Path(folder) / "missing.txt")

    def test_decimal_weights(self):
        nodes = ["A", "B", "C"]
        edges = [("A", "B", 1.5), ("B", "C", -0.5)]

        distances, predecessors, cycle = bellman_ford(nodes, edges, "A")

        self.assertFalse(cycle)
        self.assertAlmostEqual(distances["C"], 1.0)

    def test_unreachable_cycle(self):
        nodes = ["A", "B", "C", "D"]
        edges = [("A", "B", 2), ("C", "D", -2), ("D", "C", -2)]

        distances, predecessors, cycle = bellman_ford(nodes, edges, "A")

        self.assertFalse(cycle)
        self.assertEqual(distances["C"], float("inf"))


if __name__ == "__main__":
    unittest.main(verbosity=2)
