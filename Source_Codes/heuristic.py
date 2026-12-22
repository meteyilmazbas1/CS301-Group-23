from geometry import orientation, polygon_area


def rotate(points):
    "Rotates every point by 90 degrees counterclockwise around the origin."
    return [(-y, x) for x, y in points]


def touches(p, a, q, r):
    """True if the segment a-p meets the polygon edge q-r anywhere except at a.
    p comes after a, q and r in lexicographic order."""
    if q == a or r == a:
        # The edge starts at a: it overlaps a-p only if it runs in the same direction.
        other = r if q == a else q
        return orientation(a, p, other) == 0 and other > a
    side_q = orientation(a, p, q)
    side_r = orientation(a, p, r)
    if side_q == 0 and side_r == 0:
        return max(q, r) > a
    if side_q == side_r:
        return False
    return orientation(q, r, a) != orientation(q, r, p)


def can_insert(polygon, i, p):
    "True if edge i can be replaced by the path polygon[i] - p - polygon[i+1]. O(n)"
    n = len(polygon)
    a, b = polygon[i], polygon[(i + 1) % n]
    px, py = p
    ax, ay = a
    bx, by = b
    dax, day = px - ax, py - ay
    dbx, dby = px - bx, py - by
    q = polygon[-1]
    # Side of q with respect to the lines a-p and b-p
    qa = dax * (q[1] - ay) - day * (q[0] - ax)
    qb = dbx * (q[1] - by) - dby * (q[0] - bx)
    for j in range(n):  # edge (j-1, j)
        r = polygon[j]
        ra = dax * (r[1] - ay) - day * (r[0] - ax)
        rb = dbx * (r[1] - by) - dby * (r[0] - bx)
        # If q and r are on the same side of a line, the edge cannot meet it.
        if (j - 1) % n != i:
            if qa * ra <= 0 and touches(p, a, q, r):
                return False
            if qb * rb <= 0 and touches(p, b, q, r):
                return False
        q, qa, qb = r, ra, rb
    return True


def sweep(points):
    """Inserts the points from left to right, each one at the edge that forms
    the smallest valid triangle with it. Returns a simple polygon, or None."""
    pts = sorted(points)
    # Starting polygon: the shortest prefix that is not on a single line
    k = 2
    while k < len(pts) and orientation(pts[0], pts[1], pts[k]) == 0:
        k += 1
    if k == len(pts):
        return None
    polygon = pts[:k + 1]
    for p in pts[k + 1:]:
        n = len(polygon)
        candidates = []
        for i in range(n):  # O(n)
            a, b = polygon[i], polygon[(i + 1) % n]
            twice_area = abs((b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]))
            if twice_area > 0:
                candidates.append((twice_area, i))
        candidates.sort()  # O(n log n)
        for _, i in candidates:  # at most n checks, O(n) each
            if can_insert(polygon, i, p):
                polygon.insert(i + 1, p)
                break
        else:
            return None  # possible only if some points are collinear
    return polygon


def heuristic(points):
    "Greedy insertion from 4 directions. Returns (polygon, area)."
    if len(points) < 3:
        raise ValueError("at least 3 points are needed")
    if len(set(points)) != len(points):
        raise ValueError("points must be distinct")
    best_polygon = None
    best_area = None
    rotated = list(points)
    for k in range(4):
        polygon = sweep(rotated)
        if polygon is not None:
            for _ in range((4 - k) % 4):  # rotate back to the original position
                polygon = rotate(polygon)
            area = polygon_area(polygon)
            if best_area is None or area < best_area:
                best_area = area
                best_polygon = polygon
        rotated = rotate(rotated)
    if best_polygon is None:
        raise ValueError("no simple polygon found (all points may be collinear)")
    return best_polygon, best_area


if __name__ == "__main__":
    poly, area = heuristic([(0, 0), (6, 0), (0, 6), (1, 1)])
    assert area == 6
    poly, area = heuristic([(0, 0), (4, 0), (4, 4), (0, 4)])
    assert area == 16
    print("heuristic tests passed")
