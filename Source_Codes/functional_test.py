"""Functional tests of heuristic.py (Section 7). Run: python functional_test.py -v"""
import random
import unittest
from fractions import Fraction
from brute_force import brute_force
from generator import generate_points
from geometry import polygon_area
from heuristic import can_insert, heuristic, sweep, touches


# --- Independent oracle: exact arithmetic, does not use heuristic.py or is_simple ---

def side(a, b, c):
    v = (Fraction(b[0]) - Fraction(a[0])) * (Fraction(c[1]) - Fraction(a[1])) \
        - (Fraction(b[1]) - Fraction(a[1])) * (Fraction(c[0]) - Fraction(a[0]))
    return (v > 0) - (v < 0)


def on_segment(a, b, c):
    return side(a, b, c) == 0 and min(a, b) <= c <= max(a, b)


def meet(a, b, c, d):
    if on_segment(a, b, c) or on_segment(a, b, d) or on_segment(c, d, a) or on_segment(c, d, b):
        return True
    return side(a, b, c) != side(a, b, d) and side(c, d, a) != side(c, d, b)


def valid(polygon, points):
    "The polygon uses every point exactly once and is simple."
    if sorted(polygon) != sorted(points):
        return False
    n = len(polygon)
    for i in range(n):
        a, b, c = polygon[i], polygon[(i + 1) % n], polygon[(i + 2) % n]
        if on_segment(a, b, c) or on_segment(b, c, a):  # edge folds back on its neighbor
            return False
        for j in range(i + 2, n):
            if (j + 1) % n != i and meet(a, b, polygon[j], polygon[(j + 1) % n]):
                return False
    return True


class BlackBox(unittest.TestCase):

    def check(self, points, expected=None):
        polygon, area = heuristic(points)
        self.assertTrue(valid(polygon, points))
        self.assertAlmostEqual(area, polygon_area(polygon))
        if expected is not None:
            self.assertAlmostEqual(area, expected)

    # Invalid input classes
    def test_B01_fewer_than_three_points(self):
        for points in ([], [(0, 0)], [(0, 0), (1, 1)]):
            self.assertRaises(ValueError, heuristic, points)

    def test_B02_duplicate_points(self):
        self.assertRaises(ValueError, heuristic, [(0, 0), (1, 0), (0, 1), (1, 0)])

    def test_B03_all_points_collinear(self):
        self.assertRaises(ValueError, heuristic, [(0, 0), (1, 1), (2, 2), (3, 3)])

    # Valid input classes with a known answer
    def test_B04_triangle(self):  # boundary: smallest valid n
        self.check([(0, 0), (4, 0), (0, 3)], 6)

    def test_B05_one_interior_point(self):  # boundary: smallest n with more than one answer
        self.check([(0, 0), (6, 0), (0, 6), (1, 1)], 6)

    def test_B06_convex_position(self):  # the hull is the only simple polygon
        self.check([(0, 0), (4, 0), (4, 4), (0, 4)], 16)
        self.check([(k * k, (-1) ** k * k) for k in range(1, 21)])

    def test_B07_collinear_prefix(self):
        self.check([(0, 0), (1, 0), (2, 0), (3, 0), (4, 5)], 7.5)

    def test_B08_equal_x_coordinates(self):
        self.check([(0, 0), (0, 1), (0, 2), (1, 0), (1, 1), (1, 2)])

    def test_B09_negative_coordinates(self):
        self.check([(-5, -5), (5, -5), (0, 5), (0, -4)])

    def test_B10_square_grids(self):
        # Pick's theorem: no polygon through all g*g grid points is smaller than g*g/2 - 1
        for g in range(2, 9):
            points = [(x, y) for x in range(g) for y in range(g)]
            polygon, area = heuristic(points)
            self.assertTrue(valid(polygon, points))
            self.assertGreaterEqual(area, g * g / 2 - 1)

    # Random inputs
    def test_B11_random_points(self):
        for n in (3, 4, 5, 10, 25, 60):
            for seed in range(1, 21):
                self.check(generate_points(n, seed=seed))

    def test_B12_random_grid_points(self):  # many collinear points and equal coordinates
        rng = random.Random(301)
        cells = [(x, y) for x in range(5) for y in range(5)]
        for _ in range(500):
            points = rng.sample(cells, rng.randint(3, 14))
            if any(side(points[0], points[1], p) != 0 for p in points[2:]):
                self.check(points)

    def test_B13_never_better_than_brute_force(self):
        for n in range(3, 9):
            for seed in range(1, 11):
                points = generate_points(n, seed=seed)
                self.assertGreaterEqual(heuristic(points)[1], brute_force(points)[1] * (1 - 1e-9))

    def test_B14_input_order_and_input_list(self):
        points = generate_points(30, seed=7)
        original = list(points)
        area = heuristic(points)[1]
        self.assertEqual(points, original)  # the input is not modified
        random.Random(1).shuffle(points)
        self.assertEqual(heuristic(points)[1], area)


class WhiteBox(unittest.TestCase):

    def test_W01_touches_edge_starting_at_a(self):
        a, p = (0, 0), (10, 0)
        self.assertTrue(touches(p, a, a, (5, 0)))    # q == a, overlaps
        self.assertTrue(touches(p, a, (5, 0), a))    # r == a, overlaps
        self.assertFalse(touches(p, a, a, (-5, 0)))  # opposite direction
        self.assertFalse(touches(p, a, a, (5, 1)))   # not collinear

    def test_W02_touches_collinear_edge(self):
        a, p = (0, 0), (10, 0)
        self.assertTrue(touches(p, a, (3, 0), (5, 0)))
        self.assertFalse(touches(p, a, (-5, 0), (-3, 0)))

    def test_W03_touches_general_edge(self):
        a, p = (0, 0), (10, 0)
        self.assertFalse(touches(p, a, (3, 1), (5, 2)))    # both ends on the same side
        self.assertTrue(touches(p, a, (3, 1), (5, -2)))    # crosses a-p
        self.assertTrue(touches(p, a, (3, 0), (5, 2)))     # endpoint on a-p
        self.assertFalse(touches(p, a, (-3, 1), (-5, -2)))  # crosses the line, not the segment

    def test_W04_can_insert(self):
        square = [(0, 0), (4, 0), (4, 4), (0, 4)]
        p = (6, 2)
        self.assertTrue(can_insert(square, 1, p))    # visible edge
        self.assertFalse(can_insert(square, 3, p))   # a-p is blocked
        self.assertFalse(can_insert(square, 0, p))   # only a-p is blocked
        self.assertFalse(can_insert(square, 2, p))   # only b-p is blocked

    def test_W05_sweep(self):
        self.assertIsNone(sweep([(0, 0), (1, 0), (2, 0)]))          # prefix loop reaches the end
        self.assertEqual(len(sweep([(0, 0), (1, 0), (2, 0), (2, 1)])), 4)  # loop runs once
        self.assertEqual(len(sweep([(0, 0), (1, 1), (2, 0)])), 3)   # loops do not run
        self.assertEqual(len(sweep([(0, 0), (0, 2), (1, 1), (2, 1), (3, 1)])), 5)  # zero-area candidate


if __name__ == "__main__":
    unittest.main()
