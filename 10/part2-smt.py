from pathlib import Path
from z3 import Int, sat, And, Solver, Implies

lines = Path("input.txt").read_text().splitlines()

Coord = tuple[int, int]

graphs: list[tuple[list[tuple[Coord, Coord]], dict[Coord, str], int, int]] = []

starting = []
goals = []

"""
Does not finish on my input, but works on the sample input.
"""

curr: dict[tuple[int, int], str] = {}
row = 0
h = w = 0
for l in lines:
    if l == " ":
        graphs.append((list(zip(starting, goals)), curr, h , w))
        starting = []
        goals = []
        row = 0
        curr = {}
        h = w = 0
    else:
        h += 1
        w = len(l)
        for col, c in enumerate(l):
            if c == "@":
                starting.append((col, row))
            if c == "S":
                goals.append((col, row))

            curr[(col, row)] = c
        row += 1

def pretty_print(g: dict[tuple[int, int], str], h: int, w: int):
    tmp = ""
    for y in range(h):
        tmp += f"{str(y).zfill(2)}: "
        for x in range(w):
            tmp += (g[(x, y)])
        
        tmp += "\n"

    tmp += "------"
    print(tmp)

DIRS = {0: (0, -1), 1: (0, 1), 2: (-1, 0), 3: (1, 0)}
NAMES = "LRUD"

def nxtpos(g: dict[Coord, str]) -> dict[tuple[Coord, int], Coord]:
    nxt = {}
    for (x, y), ch in g.items():
        if ch == "#":
            continue
        for d, (dx, dy) in DIRS.items():
            n = (x + dx, y + dy)

            nxt[(x, y), d] = (x, y) if g.get(n, "#") == "#" else n
    return nxt

# g = Graph 
# paris = List of pairs of start, goal

def doit(paris, g, M):
        nxt = nxtpos(g)

        s = Solver()
        d = [Int(f"d_{m}") for m in range(M)]

        for m in range(M):
            s.add(0 <= d[m], d[m] < 4)
        
        coordinates = {}

        for j, (start, goal) in enumerate(paris):
            x = [Int(f"{j}_{m}_x") for m in range(M + 1)] 
            y = [Int(f"{j}_{m}_y") for m in range(M + 1)] 
            coordinates[j] = (x, y)

            # Starting position
            s.add(x[0] == start[0])
            s.add(y[0] == start[1])
            # Goal position at time = M
            s.add(x[M] == goal[0])
            s.add(y[M] == goal[1])

            for m in range(M):
                for ((cx, cy), dd), (nx, ny) in nxt.items():
                    s.add(Implies(And(x[m] == cx, y[m] == cy, d[m] == dd),
                                And(x[m + 1] == nx, y[m + 1] == ny)))

        if s.check() == sat:
            print("yippie")
            mo = s.model()
            moves = "".join(NAMES[mo.eval(v).as_long()] for v in d) # type: ignore
            paths = {j: [(mo.eval(x[t]).as_long(), mo.eval(y[t]).as_long()) for t in range(M + 1)] for j, (x, y) in coordinates.items()} # type: ignore
            return moves, paths

p = 1
for i, (pairs, g, h, w) in enumerate(graphs):
    for M in range(100):
        res = doit(pairs, g, M)
        if res:
            moves, paths = res
            p *= M
            print(f"graph {i}: {M} moves -> {moves}")
            break

print(p)