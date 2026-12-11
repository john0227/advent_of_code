import sys

fp = sys.argv[1]

with open(fp, 'r') as f:
    input = f.read().strip().split()

def repeats(barcode: str, size: int) -> bool:
    chars = [None] * size
    for i, c in enumerate(barcode):
        if c == "?":
            continue

        i %= size
        if chars[i] is None:
            chars[i] = c
            continue

        if chars[i] != c:
            return False
    return True

def solve_barcode(barcode: str) -> int:
    n = len(barcode)
    for i in range(1, n):
        if repeats(barcode, i):
            return i
    return n

def part1(barcodes: list[str]) -> int:
    ans = 0
    for b in barcodes:
        ans += solve_barcode(b)
    return ans

def part2(barcodes: list[str]) -> int:
    barcode = "".join(barcodes)
    return solve_barcode(barcode)

p1 = part1(input)
p2 = part2(input)
print(p1)
print(p2)
