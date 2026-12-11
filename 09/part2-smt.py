from part1 import get_the_grip, shapes_by_dir, compl, offsets, compute_time
from collections import deque
from z3 import EnumSort, Solver, Const, Or, Not, sat

"""
This takes forever on the real input, but it was fun so I included it in the
repo. On the small examples it works!
"""

grid, h, w = get_the_grip()

# pretty_print(grid, h, w)

missing = deque([(x, y) for x in range(w) for y in range(h) if grid[(x, y)] == "."])

def reaches_all(grid: dict[tuple[int, int], str], start: tuple[int, int]) -> set[tuple[int, int]]:
    visited = {start}
    stack = [start]

    while stack:
        pos = stack.pop()
        for dir, (dx, dy) in offsets.items():
            npos = (pos[0] + dx, pos[1] + dy)
            if npos in grid and npos not in visited and grid[npos] in shapes_by_dir[compl[dir]]:
                visited.add(npos)
                stack.append(npos)

    return visited

def compute_num_all_set(grid: dict[tuple[int, int], str]) -> int:
    return sum(1 for _ in filter(lambda x: (grid[x] != ".") and (grid[x] != "#"), grid))

s = Solver()

symbols = ["|", "-", "J", "F", "7", "L", "#"]
Label, values = EnumSort('Label', symbols)
to_label = dict(zip(symbols, values))

z_grid = [[Const(f"c_{x}_{y}", Label) for y in range(h)] for x in range(w)]

def opens_right(c):
    return Or(c == to_label["-"], c == to_label["F"], c == to_label["L"])

def opens_left(c):
    return Or(c == to_label["-"], c == to_label["J"], c == to_label["7"])

def opens_top(c):
    return Or(c == to_label["|"], c == to_label["J"], c == to_label["L"])

def opens_down(c):
    return Or(c == to_label["F"], c == to_label["7"], c == to_label["|"])

def opens(c, dir):
    return Or([c == to_label[s] for s in shapes_by_dir[dir]])

for (x, y) in grid:
    if grid[(x, y)] != ".":
        s.add(z_grid[x][y] == to_label[grid[(x, y)]])

    if grid[(x, y)] != "#":
        s.add(z_grid[x][y] != to_label["#"])

for x in range(w - 1):
    for y in range(h):
        s.add(opens_right(z_grid[x][y]) == opens_left(z_grid[x + 1][y]))

for y in range(h - 1):
    for x in range(w):
        s.add(opens_down(z_grid[x][y]) == opens_top(z_grid[x][y + 1]))

for y in range(h):
    s.add(Not(opens_left(z_grid[0][y])))
    s.add(Not(opens_right(z_grid[w - 1][y])))

for x in range(w):
    s.add(Not(opens_top(z_grid[x][0])))
    s.add(Not(opens_down(z_grid[x][h - 1])))

while s.check() == sat:
    m = s.model()

    solved = {
        (x, y): str(m.eval(z_grid[x][y], model_completion=True))
        for x in range(w)
        for y in range(h)
    }

    reached = reaches_all(solved, (0,0))
    if len(reached) == compute_num_all_set(solved):
        print(compute_time(solved, h, w))
        break
else:
    print("fuck")
