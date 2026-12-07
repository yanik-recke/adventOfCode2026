from z3 import Solver, sat, Or, And, Bool, Real
from collections import defaultdict
from pathlib import Path
from graph import get_relevant

target = "X"

input = defaultdict(list)

keys = set()

rele, _ = get_relevant(target)

for line in Path("input.txt").read_text().splitlines():
    key = line.split(" ")[0]
    if key not in rele:
        continue

    if "from" in line:
        dx, dy = line.split(" ")[2].split(",")
        input[key].append((1, dx, dy, line.split(" ")[4]))

        keys.add(key)
        keys.add(line.split(" ")[4])
    elif "between" in line:
        fst, snd = line.split(" ")[3], line.split(" ")[5]
        input[key].append((2, fst, snd))

        keys.add(key)
        keys.add(fst)
        keys.add(snd)
    else:
        input[key].append((0, *map(int, line.split(" ")[3].split(","))))
        keys.add(key)

s = Solver()

c = {
    k: (Real(f"x_{k}"), Real(f"y_{k}")) for k in keys
}

for key in input:
    for r in input[key]:
        if r[0] == 0:
            # s.add(c[key][0] == r[1])
            # s.add(c[key][1] == r[2])
            s.assert_and_track(And(c[key][0] == r[1], c[key][1] == r[2]), Bool(f"{key}:{r}"))
        elif r[0] == 1:
            dx, dy = eval(r[1]), eval(r[2])
            o = r[3]

            # s.add(c[key][0] == (c[o][0] + dx))
            # s.add(c[key][1] == (c[o][1] + dy))
            s.assert_and_track(And(c[key][0] == (c[o][0] + dx), c[key][1] == (c[o][1] + dy)), Bool(f"{key}:{r}"))
        elif r[0] == 2:
            o1, o2 = r[1], r[2]
            # s.add(2 * c[key][0] == c[o1][0] + c[o2][0])
            # s.add(2 * c[key][1] == c[o1][1] + c[o2][1])
            s.assert_and_track(And(2 * c[key][0] == c[o1][0] + c[o2][0], 2 * c[key][1] == c[o1][1] + c[o2][1]), Bool(f"{key}:{r}"))
        else:
            print("????")

# not it 14932, 13429
# 15464,14308
# 17840,18011
if s.check() == sat:
    print("yippie")
    m = s.model()

    print(m.eval(c[target][0]), m.eval(c[target][1]))
else:
    for lbl in s.unsat_core():
        print(lbl)

