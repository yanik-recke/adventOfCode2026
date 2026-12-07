from pathlib import Path
from collections import deque

# 0 -> coordinates
# 1 -> offset
# 2 -> between
input: dict[str, tuple] = {s.split(" ")[0]: (0, *s.split(" ")[3].split(",")) if "at" in s else (1, *s.split(" ")[2].split(","), s.split(" ")[4]) if "+" in s or "-" in s else (2, s.split(" ")[3], s.split(" ")[5]) for s in Path("input.txt").read_text().splitlines()}

important, q = [], deque(["SHOVEL"])

while q:
    curr = q.popleft()
    important.append(curr)

    dependson = input[curr]

    if dependson[0] == 1:
        q.append(dependson[3])
    if dependson[0] == 2:
        q.append(dependson[1])
        q.append(dependson[2])

known = {}
while important:
    key = important.pop()
    tup = input[key]

    if tup[0] == 0:
        known[key] = (int(tup[1]), int(tup[2]))
    elif tup[0] == 1:
        known[key] = (known[tup[3]][0] + eval(tup[1]), known[tup[3]][1] + eval(tup[2]))
    elif tup[0] == 2:
        known[key] = (((known[tup[1]][0] + known[tup[2]][0]) // 2), ((known[tup[1]][1] + known[tup[2]][1]) // 2))

    if key not in known:
        raise OverflowError()

print(known["SHOVEL"])
