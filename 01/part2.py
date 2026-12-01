from pathlib import Path
from collections import Counter
from math import prod

print(prod(int(x[0]) for x in Counter(Path("input.txt").read_text().splitlines()).most_common()[::-1][:3]))