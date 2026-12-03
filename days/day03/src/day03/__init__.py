from core import *


def main() -> None:
    data = load().strip()
    grid = {}
    for y, row in enumerate(data.split()):
        for x, c in enumerate(row):
            if c == "#":
                grid[x, y] = c

    aligned = set()
    oriented = set()
    for a, b in combinations(grid, 2):
        ax, ay = a
        bx, by = b
        dx, dy = bx - ax, by - ay
        rx, ry = -dy, dx

        is_aligned = any(p == 0 for p in (rx, ry))
        seen = aligned if is_aligned else oriented

        candidates = (
            (a, b, (ax - rx, ay - ry), (bx - rx, by - ry)),
            (a, b, (ax + rx, ay + ry), (bx + rx, by + ry)),
        )
        for k in candidates:
            if all(p in grid for p in k):
                seen.add(tuple(sorted(k)))
    print(len(aligned))
    print(len(aligned) + len(oriented))
