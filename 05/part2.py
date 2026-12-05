from pathlib import Path
from collections import deque
import math

buttons = [b.replace("[", "").replace("]", "") for b in Path("input.txt").read_text().splitlines()[0].split(" ")]

numbers = set()
numbers.add(0)

deadend = set()

def press(num: int, but: str) -> int:
    pre = num

    if "*" in but:
        num *= int(but[1:])
    elif "/" in but:
        num //= int(but[1:])
    elif "->" in but:
        num = int(str(num).replace(but[:but.index("-")], but[but.index(">") + 1:]))
    elif "oct" == but:
        num = int(oct(num)[2:])
    elif "bksp" == but:
        s = str(num)
        if num == 0: return 0
        if (math.floor(math.log10(num)) + 1) == 1:
            num = 0
        else:
            num = int(s[:len(s) - 1])
    else:
        num = int(str(num) + but)

    if num > 0 and (math.floor(math.log10(num)) + 1) > 4:
        deadend.add((num, but))
        return pre
    else:
        return num


for b in buttons:
    q = deque()
    # curr number, times pressed, button to press
    q.append((0, 0, b))

    while q:
        n, t, cb = q.popleft()

        if (n, cb) not in deadend:
            deadend.add((n, cb))
            n = press(n, cb)
            numbers.add(n)
            
            for db in buttons:
                if (n, cb) not in deadend:
                    q.append((n, t, db))

print(sum(numbers))


        
        

