from pathlib import Path
import networkx as nx

G = nx.Graph()
G.add_edges_from([(int(x.split("-")[0]), int(y)) for x in Path("input.txt").read_text().splitlines() for y in x.split("-")[1].split(",")])
print(nx.center(G))
