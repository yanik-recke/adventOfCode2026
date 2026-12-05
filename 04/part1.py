from pathlib import Path
from collections import Counter, defaultdict

lines = Path("input.txt").read_text().splitlines()

input = []
cost = 0
for l in Path("input.txt").read_text().splitlines():
    if len(Counter(l)) == 1 and l[0] == "?":
        cost += 1
    else:
        input.append(l)

singles = 0
temp = defaultdict(int)

nosingles = []

# singles
# (leftover from my initial approach)
for l in input:
    c = Counter(l)
    if "?" in c:
        c.pop("?")

    if len(c) == 1:
        singles += 1
        cost += 1
    else:
        nosingles.append(l)

    temp[len(c)] += 1


def compare(s1: str, s2: str) -> tuple[bool, str, str]:
    if len(s1) != len(s2): return (False, s1, s2)

    l1, l2 = [c for c in s1], [c for c in s2]
    
    for i, _ in enumerate(l1):
        if l1[i] != "?" and l2[i] != "?":
            if l1[i] != l2[i]: return (False, s1, s2)
        elif l1[i] == "?" and l2[i] != "?":
            l1[i] = l2[i]
        elif l1[i] != "?" and l2[i] == "?":
            l2[i] = l1[i]

    return (True, "".join(l1), "".join(l2))

for l in nosingles:
    c = Counter(l)
    done = False

    size = 2
    while not done and size < len(l):
        works = True
        compidx = size
        window = l[:size]
        while works and compidx < len(l):
            if compidx + size >= len(l):
                compwin = l[compidx:]
                while len(compwin) < len(window):
                    compwin += "?"
            else:
                compwin = l[compidx: compidx + size]

            same, s1, s2 = compare(window, compwin)

            if same:
                window = s1
                compwin = s2
                compidx += size
            else:
                works = False

        if works: 
            done = True
        else: 
            size += 1

    # print(f"found {size} for {l}")
    cost += size
            
print(cost)
