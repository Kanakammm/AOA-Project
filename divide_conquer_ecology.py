# =====================================================
# Divide-and-Conquer Algorithm for Closest Ecological Sites
# =====================================================
import math
import random

def distance(p1, p2):
    """Compute Euclidean distance between two points."""
    return math.hypot(p1[0] - p2[0], p1[1] - p2[1])

def brute_force(points):
    """Brute-force for small sets."""
    min_dist = float('inf')
    for i in range(len(points)):
        for j in range(i + 1, len(points)):
            min_dist = min(min_dist, distance(points[i], points[j]))
    return min_dist

def strip_closest(strip, d):
    """Check points in the strip (within d of midline)."""
    min_dist = d
    strip.sort(key=lambda p: p[1])  # sort by y-coordinate
    for i in range(len(strip)):
        for j in range(i + 1, min(i + 7, len(strip))):
            if distance(strip[i], strip[j]) < min_dist:
                min_dist = distance(strip[i], strip[j])
    return min_dist

def closest_pair(points):
    """Main divide-and-conquer recursive function."""
    n = len(points)
    if n <= 3:
        return brute_force(points)
    mid = n // 2
    mid_x = points[mid][0]

    left = points[:mid]
    right = points[mid:]

    d1 = closest_pair(left)
    d2 = closest_pair(right)
    d = min(d1, d2)

    # Build strip of points within distance d of midline
    strip = [p for p in points if abs(p[0] - mid_x) < d]
    return min(d, strip_closest(strip, d))

# === Simulation ===
if __name__ == "__main__":
    # Generate random ecological sampling sites (x, y)
    n = 100
    points = [(random.random(), random.random()) for _ in range(n)]
    points.sort(key=lambda p: p[0])

    result = closest_pair(points)
    print(f"Closest distance between ecological sites: {result:.6f}")
