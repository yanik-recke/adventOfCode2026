from pathlib import Path

seed, start, length = Path("input.txt").read_text().splitlines()
seed = seed.split(": ")[1]
start = int(start.split(": ")[1])
length = int(length.split(": ")[1])

rl = start + length

s, step = seed, 0
offset = 1
while len(s) < rl: 
    s += s[step:step + (step + 1)][::-1]
    step += 1

print(s[start - 1:(start - 1) + length])
