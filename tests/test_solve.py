import unittest

from src.solve import max_independent_set_tree


class MaximumIndependentSetTreeTests(unittest.TestCase):
    def test_seven_vertex_example_and_reconstruction(self):
        edges = [(1, 2), (1, 3), (2, 4), (2, 5), (3, 6), (3, 7)]
        size, chosen = max_independent_set_tree(7, edges)

        self.assertEqual(size, 5)
        self.assertEqual(chosen, [1, 4, 5, 6, 7])
        self.assertEqual(size, len(chosen))
        self.assertTrue(
            all(not (u in chosen and v in chosen) for u, v in edges)
        )

    def test_single_vertex(self):
        self.assertEqual(max_independent_set_tree(1, []), (1, [1]))

    def test_path_and_deterministic_tie_breaking(self):
        self.assertEqual(
            max_independent_set_tree(4, [(1, 2), (2, 3), (3, 4)]),
            (2, [2, 4]),
        )

    def test_star(self):
        self.assertEqual(
            max_independent_set_tree(5, [(1, 2), (1, 3), (1, 4), (1, 5)]),
            (4, [2, 3, 4, 5]),
        )

    def test_deep_path_does_not_depend_on_recursion_limit(self):
        n = 5000
        edges = [(vertex, vertex + 1) for vertex in range(1, n)]
        size, chosen = max_independent_set_tree(n, edges)

        self.assertEqual(size, (n + 1) // 2)
        self.assertEqual(len(chosen), size)
        self.assertEqual(chosen, list(range(2, n + 1, 2)))

    def test_rejects_invalid_trees(self):
        invalid_cases = [
            (0, [], 1),
            (2, [], 1),
            (3, [(1, 2), (1, 2)], 1),
            (3, [(1, 2), (2, 4)], 1),
            (2, [(1, 1)], 1),
            (1, [], 2),
        ]
        for n, edges, root in invalid_cases:
            with self.subTest(n=n, edges=edges, root=root):
                with self.assertRaises(ValueError):
                    max_independent_set_tree(n, edges, root)


if __name__ == "__main__":
    unittest.main()
