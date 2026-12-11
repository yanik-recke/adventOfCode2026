from pathlib import Path
import networkx as nx

lines = Path("input.txt").read_text().splitlines()

graphs: list[tuple[list[tuple[int, int]], dict[tuple[int, int], str], int, int]] = []
starting = []
goals = []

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

offsets = [(0, -1), (1, 0), (0, 1), (-1, 0)]

score = 1
for i, (paris, g, h, w) in enumerate(graphs):
    ng = nx.Graph()
    for (x, y), c in g.items():
        if c != "#":
            for dx, dy in offsets:
                npos = (x + dx, y + dy)
                if npos in g and g[npos] != "#":
                    ng.add_edge((x, y), (npos[0], npos[1]))

    moves = 0
    for start, goal in paris:
        print(nx.shortest_path_length(ng, start, goal))
        moves += nx.shortest_path_length(ng, start, goal)

    score *= moves


print(score)


