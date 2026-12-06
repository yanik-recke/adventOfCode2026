from pathlib import Path
import networkx as nx

print(nx.center(nx.Graph([(int(x.split("-")[0]), int(y)) for x in Path("input.txt").read_text().splitlines() for y in x.split("-")[1].split(",")])))
