import sys

fp = sys.argv[1]

with open(fp, 'r') as f:
    input = f.read().strip().split()

# create board
board = []
for line in input:
    board.append(list(line))

def count_squares(points, count_diagonal=False):
    ans = 0
    for r, c in points:
        for r1, c1 in points:
            dr = r1 - r
            dc = c1 - c

            if not count_diagonal and dr != 0:
                continue
            if dr <= 0 or dc < 0:  # prevent double counting of squares
                continue

            # (r, c)   -> point1
            # (r1, c1) -> point2
            pt3 = (r1 + dc, c1 - dr)
            pt4 = (r + dc, c - dr)
            if pt3 in points and pt4 in points:
                ans += 1
    return ans

def part1(points):
    return count_squares(points, count_diagonal=False)

def part2(points):
    return count_squares(points, count_diagonal=True)

points = set((r, c) for r, row in enumerate(board) for c, col in enumerate(row) if col == "#")

p1 = part1(points)
p2 = part2(points)
print(p1 + p2)
