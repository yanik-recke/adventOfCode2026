from pathlib import Path

lines = Path("input.txt").read_text().splitlines()

h = len(lines)
w = len(lines[0])

trees = {
    (c, r) for r, l in enumerate(lines) for c, y in enumerate(l) if y == "#"
}

squares = 0

for (x, y) in trees:
    # scan downwards of x coordinate
    for tmpy in range(y + 1, h):
        if (x, tmpy) in trees:
            dist = tmpy - y

            # if both in trees => square
            if (x + dist, y) in trees and (x + dist, y + dist) in trees:
                squares += 1

print(squares)
