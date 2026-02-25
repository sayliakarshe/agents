import re

S = input().strip()
k = input().strip()

pattern = f'(?={re.escape(k)})'
matches = list(re.finditer(pattern, S))

if matches:
    for match in matches:
        start = match.start()
        end = start + len(k) - 1
        print((start, end))
else:
    print((-1, -1))