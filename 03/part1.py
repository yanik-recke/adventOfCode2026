from pathlib import Path

lines = Path("input.txt").read_text().splitlines()

h = len(lines)
w = len(lines[0])

trees = {
    (c, r) for r, l in enumerate(lines) for c, y in enumerate(l) if y == "#"
}

sorted_by_x = {
    c: (c, r) for (c, r) in sorted(trees, key=lambda x: x[0])
}

sorted_by_y = {
    r: (c, r) for (c, r) in sorted(trees, key=lambda x: x[1])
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
