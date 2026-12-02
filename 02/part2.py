from pathlib import Path
from part1 import solve
from collections import Counter

left = Counter(Path("input.txt").read_text().splitlines()[0])

pattern = "roygbvroygbv"
lookup = {c: i for i, c in enumerate(pattern[:6])}

def part2(start: str):
    pos = start

    longest = ""
    last_max_steps = 5

    while last_max_steps > -1: 
        # check if we still have same char left over
        if left[pos] > 0:
            longest += pos
            left[pos] -= 1
        else:
            # find next max
            while last_max_steps >= 0 and left[pattern[lookup[pos] + last_max_steps]] == 0:
                last_max_steps -= 1

            if last_max_steps == -1:
                break
            else:
                pos = pattern[lookup[pos] + last_max_steps]
                last_max_steps = 5

    return solve(longest)

# guess starting char
print(max([part2(x) for x in pattern[:6]]))
