from pathlib import Path
from collections import defaultdict
import networkx as nx

def get_relevant(t: str):
    input = defaultdict(list)
    keys = set()
    G = nx.Graph()
    for line in Path("input.txt").read_text().splitlines():
        key = line.split(" ")[0]
        keys.add(key)
        if "+" in line or "-" in line:
            dx, dy = line.split(" ")[2].split(",")
            input[key].append((1, dx, dy, line.split(" ")[4]))

            dx = dx.replace("+", "-") if "+" in dx else dx.replace("-", "+")
            dy = dy.replace("+", "-") if "+" in dy else dy.replace("-", "+")

            input[line.split(" ")[4]].append((1, dx, dy, key))

            keys.add(line.split(" ")[4])
        elif "between" in line:
            fst, snd = line.split(" ")[3], line.split(" ")[5]
            input[key].append((2, fst, snd)) # (fst + snd) // 2
            input[fst].append((3, key, snd)) # snd - key - 1
            input[snd].append((4, fst, key)) # fst + key + 1

            keys.add(fst)
            keys.add(snd)
        else:
            input[key].append((0, *map(int, line.split(" ")[3].split(","))))
            G.add_node(key, label="SINGLE")


    for i in input:
        l = input[i]
        for e in l:
            if e[0] == 1:
                G.add_edge(i, e[3], label=str(e))
            elif e[0] == 2:
                G.add_edge(i, e[1], label=str(e))
                G.add_edge(i, e[2], label=str(e))

    relevant = set()
    for key in input.keys():
        if key != t:
            try:
                path = nx.shortest_path(G, source=t, target=key)
                for n in path:
                    relevant.add(n)
            except:
                G.remove_node(key)

    # nx.write_graphml(G, "graph.graphml")

    return ({x: input[x] for x in filter(lambda x: x in relevant, input)}, keys)
