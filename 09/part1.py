from pathlib import Path

offsets = {
    "U": (0, -1),
    "R": (1, 0),
    "D": (0, 1),
    "L": (-1, 0)
}

shapes_by_dir = {
    "U": set(["|", "L", "J"]),
    "R": set(["-", "L", "F"]),
    "D": set(["|", "F", "7"]),
    "L": set(["-", "7", "J"]),
}

single_shapes = {
    ("U", "R"): "L",
    ("L", "R"): "-",
    ("U", "D"): "|",
    ("U", "L"): "J",
    ("L", "D"): "7",
    ("R", "D"): "F",

    ("R", "U"): "L",
    ("R", "L"): "-",
    ("D", "U"): "|",
    ("L", "U"): "J",
    ("D", "L"): "7",
    ("D", "R"): "F",
}

compl = {
    "U": "D",
    "R": "L",
    "D": "U",
    "L": "R"
}

def pretty_print(g: dict[tuple[int, int], str], h: int, w: int):
    tmp = ""
    for y in range(h):
        tmp += f"{str(y).zfill(2)}: "
        for x in range(w):
            tmp += (g[(x, y)])
        
        tmp += "\n"

    tmp += "------"
    print(tmp)

def possible(pos: tuple[int, int], grid: dict[tuple[int, int], str]) -> list[str]:
    required = []
    possible = []
    x, y = pos

    for dir in offsets:
        nx, ny = offsets[dir][0] + x, offsets[dir][1] + y

        if (nx, ny) in grid:
            if grid[(nx, ny)] != "." and grid[(nx, ny)] in shapes_by_dir[compl[dir]]:
                required.append(dir)
            elif grid[(nx, ny)] == ".":
                possible.append(dir)
    
    if len(required) == 2:
        s = set.intersection(*[shapes_by_dir[t] for t in required])
        return list(s)
    elif len(required) == 1 and len(possible) == 1:
        s = set.intersection(*[shapes_by_dir[t] for t in (required + possible)])
        return list(s)
    elif len(possible) == 2 and len(required) == 0:
        s = set.intersection(*[shapes_by_dir[t] for t in possible])
        return list(s)
    else:
        return []


lines = Path("input.txt").read_text().splitlines()
h, w = len(lines), len(lines[0])

grid = {
    (ic, ir): s for ir, row in enumerate(lines) for ic, s in enumerate(row)
}

# corners can be set (turns out not all of them)
grid[(0,0)] = "F"
# grrrrrr 😡🫵🏼
# grid[(0, h - 1)] = "L"
grid[(w - 1, 0)] = "7"
grid[(w - 1, h - 1)] = "J"

# pretty_print(grid, h, w)

changed = True

while changed:
    changed = False
    for x in range(w):
        for y in range(h):
            if grid[(x, y)] == ".":
                p = possible((x, y), grid)
                if len(p) == 1:
                    grid[(x, y)] = p[0]
                    changed = True

# pretty_print(grid, h, w)

times = {
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
    "#": 0,
    ".": 0
}


def compute_time(g, h, w) -> int:
    time = 0
    for x in range(w):
        for y in range(h):
            if g[(x, y)] != "." and g[(x, y)] != "#":
                posf = (1 + y + x * 1000)
                time += times[g[(x, y)]] * posf

    return time


def get_the_grip(): 
    return (grid, h, w)

# too low: 7975978105
# too low: 7976009703
# print(time)
