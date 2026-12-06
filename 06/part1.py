from pathlib import Path
import networkx as nx

input: list[tuple[int, list[int]]] = [(int((x.split("-")[0])), list(map(int, [y for y in x.split("-")[1].split(",")]))) for x in Path("input.txt").read_text().splitlines()]

G = nx.Graph()

for n, l in input:
    for e in l:
        G.add_edge(n, e)

print(nx.center(G))