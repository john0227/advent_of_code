import sys

fp = sys.argv[1]

with open(fp, 'r') as f:
    input = f.read().strip().split()

def is_valid_point(n, r, c):
    return 0 <= r < n and 0 <= c < n

def check_square(board, r, c, dr, dc) -> bool:
    n = len(board)
    # point 1
    r1, c1 = r + dr, c + dc
    # point 2
    r2, c2 = r1 + dc, c1 - dr
    # point 3
    r3, c3 = r2 - dr, c2 - dc
    return (
        is_valid_point(n, r, c)   and board[r][c]   == "#" and
        is_valid_point(n, r1, c1) and board[r1][c1] == "#" and
        is_valid_point(n, r2, c2) and board[r2][c2] == "#" and
        is_valid_point(n, r3, c3) and board[r3][c3] == "#"
    )

def part1(board):
    n = len(board)
    ans = 0
    for r, row in enumerate(board):
        for c, col in enumerate(row):
            if col != "#":
                continue

            max_len = min(n - r, n - c)
            for ll in range(1, max_len):
                # if (
                #     board[r + ll][c] == "#" and
                #     board[r][c + ll] == "#" and
                #     board[r + ll][c + ll] == "#"
                # ):
                if check_square(board, r, c, 0, ll):
                    ans += 1
    return ans

def part2(board):
    n = len(board)
    ans = 0
    for r, row in enumerate(board):
        for c, col in enumerate(row):
            if col != "#":
                continue

            for ll in range(1, n):
                for i in range(1, ll + 1):
                    if check_square(board, r, c, ll, i):
                        ans += 1
                    if i != ll and check_square(board, r, c, i, ll):
                        ans += 1
    return ans

# create board
board = []
for line in input:
    board.append(list(line))

p1 = part1(board)
p2 = part2(board)
print(p1 + p2)
