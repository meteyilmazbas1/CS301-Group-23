from itertools import permutations
from geometry import polygon_area, is_simple

def brute_force(points):
    "Finds the simple polygon with the smallest area. Returns (polygon, area)."
    first = points[0]
    rest = points[1:]
    best_polygon = None
    best_area = None
    for perm in permutations(rest): 
        polygon = [first] + list(perm) #O(n)
        if is_simple(polygon):
            area = polygon_area(polygon) #O(n^2)
            if best_area is None or area < best_area:
                best_area = area
                best_polygon = polygon #O(n)
    return best_polygon, best_area


if __name__ == "__main__":
    A, B, C, D = (0, 0), (6, 0), (0, 6), (1, 1)
    poly, area = brute_force([A, B, C, D])
    assert area == 6
    poly, area = brute_force([(0, 0), (4, 0), (4, 4), (0, 4)])
    assert area == 16
    print("brute_force tests passed")