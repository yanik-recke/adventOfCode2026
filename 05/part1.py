from pathlib import Path
from collections import deque


buttons = [b.replace("[", "").replace("]", "") for b in Path("input.txt").read_text().splitlines()[0].split(" ")]

numbers = set()
numbers.add(0)

def press(num: int, but: str) -> int:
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
        if len(s) == 1:
            num = 0
        else:
            num = int(s[:len(s) - 1])
    else:
        num = int(str(num) + but)

    return num


for b in buttons:
    q = deque()
    # curr number, times pressed, button to press
    q.append((0, 0, b))

    while q:
        n, t, cb = q.popleft()
        n = press(n, cb)
        numbers.add(n)
        
        t += 1

        if t < 3:
            for db in buttons:
                q.append((n, t, db))

print(sum(numbers))


        
        

