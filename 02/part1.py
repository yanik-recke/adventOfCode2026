from pathlib import Path

instr = Path("input.txt").read_text().splitlines()[0]

def solve(instr):
    lookup = {
        "r": {
            "r": 6, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5,
        },
        "o": {
            "r": 5, "o": 6, "y": 1, "g": 2, "b": 3, "v": 4,
        },
        "y": {
            "r": 4, "o": 5, "y": 6, "g": 1, "b": 2, "v": 3,
        },
        "g": {
            "r": 3, "o": 4, "y": 5, "g": 6, "b": 1, "v": 2,
        },
        "b": {
            "o": 3, "r": 2, "y": 4, "g": 5, "b": 6, "v": 1,
        },
        "v": {
            "r": 1, "o": 2, "y": 3, "g": 4, "b": 5, "v": 6,
        },
    }

    steps = 0
    pos = "r"

    for next_pos in instr:
        steps += lookup[pos][next_pos]
        pos = next_pos
        
    return steps

# print(solve(instr))