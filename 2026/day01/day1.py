from collections import Counter
import sys

fp = sys.argv[1]

with open(fp, 'r') as f:
    input = f.read().strip().split()

counter = Counter(input)

# part 1
common3 = sorted(counter, key=lambda v: counter[v], reverse=True)[:3]
ans = 1
for num in common3:
    ans *= int(num)
print(ans)

# part 2
least_common3 = sorted(counter, key=lambda v: counter[v])[:3]
ans = 1
for num in least_common3:
    ans *= int(num)
print(ans)
