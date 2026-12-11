from pathlib import Path
from collections import deque

lines = Path("input.txt").read_text().splitlines()

Coord = tuple[int, int]

graphs: list[tuple[list[tuple[Coord, Coord]], dict[Coord, str], int, int]] = []

starting = []
goals = []

curr: dict[tuple[int, int], str] = {}
row = 0
h = w = 0

# Needs a space between the graphs and a trailing space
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

def bfs(paris, g):
    nxt = nxtpos(g)
    start = tuple(s for s, _ in paris)
    goal = tuple(gl for _, gl in paris)

    prev = {start: None}
    q = deque([start])

    while q:
        state = q.popleft()
        
        if state == goal:
            p = []
            while prev[state] != None:
                state, d = prev[state] # type: ignore
                p.append(NAMES[d])
            return p
        else:
            for d in DIRS:
                nstate = tuple(nxt[p, d] for p in state)
                if nstate not in prev:
                    prev[nstate] = (state, d) # type: ignore
                    q.append(nstate)

    return None

p = 1
for i, (pairs, g, h, w) in enumerate(graphs):
    res = bfs(pairs, g)
    if res:
        path = res
        p1 *= len(path)

print(p)
        