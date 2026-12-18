import random

def generate_points(n, seed=None, max_coord=1000):
    rng = random.Random(seed)
    seen = set()
    points = []
    while len(points) < n:
        x = rng.uniform(0, max_coord)
        y = rng.uniform(0, max_coord) # O(n)
        p = (x, y)
        if p not in seen:
            seen.add(p)
            points.append(p) # O(n)
    return points


if __name__ == "__main__":
    pts = generate_points(10, seed=1)
    assert len(pts) == 10
    assert len(set(pts)) == 10                      
    assert pts == generate_points(10, seed=1)      
    assert pts != generate_points(10, seed=2)      
    print("The generator passed the tests.")