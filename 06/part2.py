from pathlib import Path
from collections import defaultdict, Counter
import math

input: list[tuple[int, list[int]]] = [(int((x.split("-")[0])), list(map(int, [y for y in x.split("-")[1].split(",")]))) for x in Path("input.txt").read_text().splitlines()]

connections = defaultdict(set)

for x, l in input:
    for y in l:
        connections[x].add(y)
        connections[y].add(x)

h = w = int(math.sqrt(len(connections)))

"""
I originally started with the grid as a list of
lists which is why I am addressing cells via (row, col)
instead of (col, row).
"""
grid: dict[tuple[int, int], int] = {} 

def pretty_print(g):
    for row in range(h):
        tmp = ""
        if row > 0:
            tmp += "|     " * w
            tmp += "\n"
        for col in range(w):
            if col > 0:
                tmp += "--"

            if (row, col) in g:
                s = str(g[(row, col)])
                while len(s) < 4:
                    s = "0" + s
                tmp += s
            else:
                tmp += "SSSS"
        print(tmp)

# pretty_print(grid)

# find a corner
curr = None
while not curr:
    for k in connections:
        if len(connections[k]) == 2: curr = k

if not curr: raise OverflowError

placed = set()
# build outer ring, step by step
# top row
for col in range(0, w):
    grid[(0, col)] = curr
    placed.add(curr)
    prev = curr

    while prev == curr:
        for n in connections[curr]:
            if len(connections[n]) <= 3 and n not in placed:
                curr = n
                break

# right col
for row in range(1, h):
    grid[(row, w - 1)] = curr
    placed.add(curr)
    prev = curr

    while prev == curr:
        for n in connections[curr]:
            if len(connections[n]) <= 3 and n not in placed:
                curr = n
                break


# bottom row
for col in range(w - 2, -1, -1):
    grid[(h - 1, col)] = curr
    placed.add(curr)
    prev = curr

    while prev == curr:
        for n in connections[curr]:
            if len(connections[n]) <= 3 and n not in placed:
                curr = n
                break

# left col
for row in range(h - 2, 0, -1):
    grid[(row, 0)] = curr
    placed.add(curr)
    prev = curr

    if row > 1:
        while prev == curr:
            for n in connections[curr]:
                if len(connections[n]) <= 3 and n not in placed:
                    curr = n
                    break

# pretty_print(grid)

offsets = [(1, 0), (-1, 0), (0, 1), (0, -1)]

def find_shared(conns: list[int]) -> int:
    all: list[int] = []
    for c in conns:
        for e in connections[c]:
            if e not in placed:
                all.append(e)

    return Counter(all).most_common(1)[0][0]

for row in range(h):
    for col in range(w):
        if (row, col) not in grid:
            conns = []
            for dr, dc in offsets:
                if (row + dr, col + dc) in grid:
                    conns.append(grid[(row + dr, col + dc)])

            # for all these conns find shared conn
            p = find_shared(conns)
            grid[(row, col)] = p
            placed.add(p)


def find_1_2_3(g):
    result = {}

    for pos in g:
        if g[pos] == 1:
            result[1] = pos

        if g[pos] == 2:
            result[2] = pos

        if g[pos] == 3:
            result[3] = pos

        if g[pos] == 2026:
            result[2026] = pos

    return result

# pretty_print(grid)

# print("---")

# # flip down
# for row in range(h // 2):
#     for col in range(w):
#         temp = grid[(row, col)]
#         grid[(row, col)] = grid[(h - 1 - row, col)]
#         grid[(h - 1 - row, col)] = temp

# # flip right
# for row in range(h):
#     for col in range(w // 2):
#         temp = grid[(row, col)]
#         grid[(row, col)] = grid[(row, w - 1 - col)]
#         grid[(row, w - 1 - col)] = temp

# remember x = col, y = row so (row, col)
target_1 = (30, 47)
originals = find_1_2_3(grid)

drow, dcol = target_1[0] - originals[1][0], target_1[1] - originals[1][1]

row, col = originals[2026]

# 49,31 not it 🤦🏼‍♂️ because it is 31,49 
print(f"{row + drow},{col + dcol}")