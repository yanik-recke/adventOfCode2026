from part1 import get_the_grip, shapes_by_dir, compl, offsets, compute_time

grid, h, w = get_the_grip()

def reaches_all(grid: dict[tuple[int, int], str], start: tuple[int, int]) -> set[tuple[int, int]]:
    visited = {start}
    stack = [start]

    while stack:
        pos = stack.pop()
        for dir, (dx, dy) in offsets.items():
            npos = (pos[0] + dx, pos[1] + dy)
            if npos in grid and npos not in visited and grid[npos] in shapes_by_dir[compl[dir]]:
                visited.add(npos)
                stack.append(npos)

    return visited

def compute_num_all_set(grid: dict[tuple[int, int], str]) -> int:
    return sum(1 for _ in filter(lambda x: (grid[x] != ".") and (grid[x] != "#"), grid))

def closed_loop(grid, start) -> tuple[bool, int]:
    visited = {start}
    stack = [start]

    while stack:
        curr = stack.pop()
        for dir, (dx, dy) in offsets.items():
            npos = (curr[0] + dx, curr[1] + dy)
            if npos in grid and grid[curr] in shapes_by_dir[dir]:
                if grid[npos] == ".":
                    return False, 0
                if npos not in visited and grid[npos] in shapes_by_dir[compl[dir]]:
                    visited.add(npos)
                    stack.append(npos)

    return True, len(visited)

ALL = ["|", "-", "L", "J", "7", "F"]

def options(pos, grid):
    res = []
    for shape in ALL:
        fine = True
        for dir, (dx, dy) in offsets.items():
            n = grid.get((pos[0] + dx, pos[1] + dy), "#")
            if n == ".":
                continue
            neighbour_opens = n in shapes_by_dir[compl[dir]]
            i_open = shape in shapes_by_dir[dir]
            if i_open != neighbour_opens:
                fine = False
                break
        if fine:
            res.append(shape)
    return res
total = sum(1 for v in grid.values() if v != "#")

def pre_loop(grid, pos):
    closed, size = closed_loop(grid, pos)
    return closed and size < total

def fill(grid):
    changed = True
    while changed:
        changed = False
        for pos, val in grid.items():
            if val != ".":
                continue
            opts = options(pos, grid)
            if not opts:
                return None
            if len(opts) == 1:
                grid[pos] = opts[0]
                if pre_loop(grid, pos):
                    return None
                changed = True
    return grid

def solve(grid):
    grid = fill(grid)
    if grid is None:
        return None
    dots = [p for p, v in grid.items() if v == "."]
    if not dots:
        start = next(p for p, v in grid.items() if v != "#")
        return grid if len(reaches_all(grid, start)) == total else None
    pos = min(dots, key=lambda p: len(options(p, grid)))
    for shape in options(pos, grid):
        g2 = grid.copy()
        g2[pos] = shape
        if pre_loop(g2, pos):
            continue
        result = solve(g2)
        if result is not None:
            return result
    return None

print(compute_time(solve(grid), h, w))