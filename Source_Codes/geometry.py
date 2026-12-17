def polygon_area(points):
    """Sıralı köşelerden çokgenin alanını döndürür."""
    # Area = |Σ (xᵢ · yᵢ₊₁ − xᵢ₊₁ · yᵢ)| / 2
    n = len(points)
    total = 0
    for i in range(n):
        x1, y1 = points[i]
        x2, y2 = points[(i+1) % n]
        total += x1*y2 - x2*y1
    return abs(total) / 2

def orientation(p, q, r):
    # Value = (q.x − p.x) · (r.y − p.y) − (q.y − p.y) · (r.x − p.x)
    val = (q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0])
    if val > 0:
        return 1
    elif val < 0:
        return -1 
    else:
        return 0

def segments_intersect(p1, p2, p3, p4):
    
    orientation1 = orientation(p1, p2, p3)
    orientation2 = orientation(p1, p2, p4)
    orientation3 = orientation(p3, p4, p1)
    orientation4 = orientation(p3, p4, p2)
    if orientation1 != orientation2 and orientation3 != orientation4:
        return True
    else:
        return False    

def is_simple(points):
    
    n = len(points)
    for i in range(n):
        for j in range(i +1, n):
            # Adjacent sides do not intersect
            if j == (i + 1) % n or i == (j + 1) % n:
                continue
            if segments_intersect(points[i], points[(i + 1) % n], points[j], points[(j + 1) % n]):
                return False
    return True

if __name__ == "__main__":

    A, B, C, D = (0, 0), (6, 0), (0, 6), (1, 1)
    assert polygon_area([A, B, C, D]) == 15
    assert polygon_area([A, B, D, C]) == 6
    assert polygon_area([A, C, B, D]) == 15
    assert polygon_area([(0, 0), (4, 0), (4, 4), (0, 4)]) == 16
    print("polygon_area tests passed")
    assert orientation((0, 0), (4, 0), (4, 4)) == 1     # sola döner
    assert orientation((0, 0), (4, 0), (4, -4)) == -1   # sağa döner
    assert orientation((0, 0), (4, 0), (8, 0)) == 0     # aynı doğru
    print("orientation tests passed")
    assert segments_intersect((0, 0), (4, 4), (0, 4), (4, 0)) == True    # X şekli
    assert segments_intersect((0, 0), (4, 0), (0, 2), (4, 2)) == False   # paralel
    assert segments_intersect((0, 0), (4, 0), (2, 1), (2, 5)) == False   # T, değmiyor
    assert segments_intersect((0, 0), (4, 0), (2, -1), (2, 5)) == True   # birini dik kesiyor
    print("segments_intersect tests passed")
    # Set A: square
    P, Q, R, S = (0, 0), (4, 0), (4, 4), (0, 4)
    assert is_simple([P, Q, R, S]) == True
    assert is_simple([P, Q, S, R]) == False
    assert is_simple([P, R, Q, S]) == False
    # Set B: bowtie
    A, B, C, D = (0, 0), (6, 0), (0, 6), (1, 1)
    assert is_simple([A, B, C, D]) == True
    assert is_simple([A, B, D, C]) == True
    assert is_simple([A, C, B, D]) == True
    print("is_simple tests passed")