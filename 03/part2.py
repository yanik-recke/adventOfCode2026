from pathlib import Path
import math

""""
This is horribly inefficient, but it works!
"""

lines = Path("input.txt").read_text().splitlines()

h = len(lines)
w = len(lines[0])

trees = {
    (c, r) for r, l in enumerate(lines) for c, y in enumerate(l) if y != "."
}

g = [[e for e in l] for l in lines]

# Can be used to print the grid with those trees that make up the found square
def pretty_print(ps: list[tuple[int, int]]):
    for ir, row in enumerate(g):
        tmp = ""
        for ic, _ in enumerate(row):
            if (ic, ir) in ps:
                tmp += str(ps.index((ic, ir)))
            else:
                tmp += "."

        print(tmp)

ids = {}
id = 0
for t in trees: 
    ids[t] = id
    id += 1

# for every node i:
#     for every other node j:
#         compute dist(i, j) d1
#         for every other node k:
#             if (dist(j, k) == dist(i, j)): d2
#                 for every other node l:
#                     if (dist(j, k) == dist(k, l)) and dist(i, j) == dist(k, i):
#                         square found

def dist(p1: tuple[int, int], p2: tuple[int, int]):
    return math.sqrt(pow(p2[0] - p1[0], 2) + pow(p2[1] - p1[1], 2))

def man_dist(p1: tuple[int, int], p2: tuple[int, int]):
    return abs(p1[0] - p2[0]) + abs(p1[1] - p2[1])

sq = 0
found = set()
computed = set()

for c, (x, y) in enumerate(trees):
    if (x, y) in computed:
        continue

    for (ix, iy) in trees:
        if (x, y) != (ix, iy) and (ix, iy) not in computed:
            d1 = dist((x, y), (ix, iy))
            for (jx, jy) in trees:
                if (jx, jy) != (x, y) and (jx, jy) != (ix, iy) and (jx, jy) not in computed:
                    d2 = dist((ix, iy), (jx, jy))

                    # maybe wrong check != d1 (very small squares?)
                    if d1 == d2 and dist((x, y), (jx, jy)) != d1:
                        for (kx, ky) in trees:
                            if (kx, ky) != (x, y) and (kx, ky) != (ix, iy) and (kx, ky) != (jx, jy) and (kx, ky) not in computed:
                                d3 = dist((kx, ky), (jx, jy))
                                if d3 == d2 and dist((kx, ky), (x, y)) == d1:
                                    temp = sorted([ids[(x, y)], ids[(ix, iy)], ids[(jx, jy)], ids[(kx, ky)]])

                                    if (temp[0], temp[1], temp[2], temp[3]) not in found and dist((x, y), (jx, jy)) == dist((ix, iy), (kx, ky)):
                                        # pretty_print([(x, y), (ix, iy), (jx, jy), (kx, ky)])
                                        # print("-")
                                        sq += 1
                                        found.add((temp[0], temp[1], temp[2], temp[3]))

    computed.add((x, y))
    print(f"Done with {c} of {len(trees)}")

print(sq)
