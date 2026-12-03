from pathlib import Path

"""
My idea was to rotate the rings of the grid one by one and just call part 1's 
solution on each rotated state while keeping track of already seen squares 
by keeping a tuple of their ID's in sorted order. However, it turns out 
that rotating the rings does not accurately represent what I thought it did and therefore,
this approach does not work. I am still leaving this implementation here because
it was a lot of work and rotating rings of a grid might become useful at one point (maybe a later day?).
"""

lines = Path("input.txt").read_text().splitlines()

h = len(lines)
w = len(lines[0])

# (y, x) or better: (c, r) !!
init_grid = [
    [e for e in l] for l in lines
]

id = 0

for r in range(len(init_grid)):
    for c in range(len(init_grid[r])):
        if init_grid[r][c] == "#":
            init_grid[r][c] = str(id)
            id += 1

def rotate(l):
    return l[1:] + l[:1]

def rings(g, h, w):
    rings = []
    for k in range((min(h, w) + 1) // 2):
        top, bot = k, h - 1 - k
        left, right = k, w - 1 - k
        ring = []
        # left -> right
        for c in range(left, right + 1):
            ring.append(g[top][c])
        # right column
        for r in range(top + 1, bot + 1):
            ring.append(g[r][right])
        # right -> left
        if bot > top:
            for c in range(right - 1, left - 1, - 1):
                ring.append(g[bot][c])
        #left column
        if right > left:
            for r in range(bot - 1, top, -1):
                ring.append(g[r][left])

        rings.append(ring)

    return rings

def rings_to_grid(rings, h, w):
    g = []
    for r in range(h):
        g.append([])
        for c in range(w):
            g[r].append(".")

    for k in range((min(h, w) + 1) // 2):
        i = 0
        top, bot = k, h - 1 - k
        left, right = k, w - 1 - k
        # left -> right
        for c in range(left, right + 1):
            g[top][c] = rings[k][i]
            i += 1
        # right column
        for r in range(top + 1, bot + 1):
            g[r][right] = rings[k][i]
            i += 1
        # right -> left
        if bot > top:
            for c in range(right - 1, left - 1, - 1):
                g[bot][c] = rings[k][i]
                i += 1
        #left column
        if right > left:
            for r in range(bot - 1, top, -1):
                g[r][left] = rings[k][i]
                i += 1

    return g

def pretty_print(g):
    for row in g:
        tmp = ""
        for e in row:
            tmp += e
        print(tmp)

found = set()

def solve(grid):
    squares = 0
    
    for row in range(len(grid)):
        for col in range(len(grid[row])):
            if grid[row][col] != ".":
                # scan downwards of x coordinate
                for tmpy in range(row + 1, h):
                    if grid[tmpy][col] != ".":
                        dist = tmpy - row

                        if (col + dist) <= len(grid[row]) and grid[row][col + dist] != "." and (row + dist) <= len(grid) and grid[row + dist][col + dist] != ".":
                            temp = sorted([grid[row][col + dist], grid[row + dist][col + dist], grid[row][col], grid[row + dist][col]])
                            if (temp[0], temp[1], temp[2], temp[3]) not in found:
                                squares += 1
                                found.add((temp[0], temp[1], temp[2], temp[3]))
                                # 1, 3, 5, 7
                                print(found)

    return squares

rotations = ((w - 1) * 2 + (h - 1) * 2 + 1)
count = 0

for i in range(4):
    # pretty_print(init_grid)
    pretty_print(init_grid)
    print("---")

    count += solve(init_grid)
    rotated = [rotate(x) for x in rings(init_grid, h, w)]
    # merge back into grid
    init_grid = rings_to_grid(rotated, h, w)

print(count)