from pathlib import Path

seed, start, length = Path("input.txt").read_text().splitlines()
seed = seed.split(": ")[1]
start = int(start.split(": ")[1]) + 100000000000000
length = int(length.split(": ")[1])

def to_text(l: list[int]) -> str:
    s = ""
    for n in l: 
        s += chr(n + 97)

    return s

step = 0

"""
I initially had it as: indexes = [i for i, _ in enumerate(seed)] because
the example input was *abcde*, but my real input had different characters.
Noticing this took quite some time.
"""
indexes: list[int] = [ord(c) - 97 for c in seed]

rl = start + length

# not pretty, but keeping arr global allows to start at latest computed value
arr = [-1] * 100000000
arr[1], arr[2] = len(seed) + 1, len(seed) + 3

def f(s: int, last: int) -> tuple[int, int]:
    if s == 1: return (len(seed) + 1, 1)
    if s == 2: return (len(seed) + 3, 2)

    j = last
    while j <= s:
        arr[j] = arr[j - 1] + j
        j += 1

    return (arr[s], j)

prev, wouldhavebeen, needed = 2, -1, -1
s, e = 14142134, 14142139
# if running on example input use:
# s, e = 3, 141422000
for i in range(s, e, 1):
    r, prev = f(i, prev)
    if r >= rl:
        wouldhavebeen = r
        needed = i
        break

if needed == -1 or wouldhavebeen == -1: raise OverflowError

# steps needed to take: 14142136
to = (needed - 1) + needed

while step <= needed:
    if len(indexes) <= to:
        indexes += indexes[step:step + (step + 1)][::-1]
    step += 1

prevneeded = needed - 1
reconstructed = to_text(indexes[prevneeded - 1:(prevneeded - 1) + prevneeded])[::-1] + to_text(indexes[needed - 1:(needed - 1) + needed])[::-1]

m = {}
ts = wouldhavebeen - len(reconstructed) + 1
ri = 0

for index in range(ts, wouldhavebeen + 1):
    m[index] = reconstructed[ri]
    ri += 1

result = ""
for k in range(start, start + length):
    result += m[k]

print(result)