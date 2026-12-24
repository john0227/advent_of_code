import warnings
from collections import defaultdict
import sys

fp = sys.argv[1]

with open(fp, 'r') as f:
    input = f.read().strip().split()

def build_graph(lines: list[str]) -> dict[str, set[str]]:
    graph = defaultdict(set)
    for line in lines:
        src, dsts = line.split("-")
        dsts = dsts.split(",")
        for dst in dsts:
            graph[src].add(dst)
            graph[dst].add(src)
    return dict(graph)


def find_one_corner(graph: dict[str, set[str]]):
    for v, adjs in graph.items():
        if len(adjs) == 2:
            return v
    return None


def find_candidates(
    r: int, c: int,
    grid: list[list[str | None]],
    graph: dict[str, set[str]],
    num_adjacents: int,
) -> list[str]:
    up: set[str] = set() if r == 0 else graph.get(grid[r - 1][c], set())
    left: set[str] = set() if c == 0 else graph.get(grid[r][c - 1], set())
    potential_candidates = (up & left) if up and left else (up | left)

    candidates = []
    for adj in potential_candidates:
        _adjs = graph.get(adj, set())
        if (
            (r == 0 or c == 0 or adj != grid[r - 1][c - 1]) and
            (r == 0 or grid[r - 1][c] in _adjs) and
            (c == 0 or grid[r][c - 1] in _adjs) and
            len(_adjs) == num_adjacents
        ):
            candidates.append(adj)
    return candidates


def fill_grid(
    r: int, c: int,
    grid: list[list[str | None]],
    seen: set[str],
    graph: dict[str, set[str]]
):
    n = len(grid)

    # reached last column; continue to next row
    if c == n:
        return fill_grid(r + 1, 0, grid, seen, graph)

    # reached the end; no further backtrack needed
    if r == n:
        return True

    # fill (r, c) with potential candidates
    if (r, c) in ((0, 0), (0, n - 1), (n - 1, n - 1), (n - 1, 0)):
        # is corner cell; find candidates with 2 adjacents
        candidates = find_candidates(r, c, grid, graph, 2)
    elif r == 0 or r == n - 1 or c == 0 or c == n - 1:
        # is edge cell; find candidates with 3 adjacents
        candidates = find_candidates(r, c, grid, graph, 3)
    else:
        # is internal cell; find candidates with 4 adjacents
        candidates = find_candidates(r, c, grid, graph, 4)

    for candidate in candidates:
        if candidate in seen:
            continue

        grid[r][c] = candidate
        seen.add(candidate)

        if fill_grid(r, c + 1, grid, seen, graph):
            return True

        grid[r][c] = None
        seen.discard(candidate)
    return False


def build_lighting_system(graph: dict[str, set[str]]):
    n = int(len(graph) ** 0.5)
    grid = [[None] * n for _ in range(n)]

    corner = find_one_corner(graph)

    grid[0][0] = corner
    fill_grid(0, 1, grid, {corner}, graph)

    return grid


def find_coord(idx: str, grid: list[list[str]]):
    for r, row in enumerate(grid):
        for c, col in enumerate(row):
            if idx == col:
                return (r, c)
    return (-1, -1)


# first 3 lines are the coordinates of 1,2,3
coords = [list(map(int, line.split(","))) for line in input[:3]]
# 4th line is target (to find coordinate of)
target = input[3]

graph = build_graph(input[4:])

# increase default recursion limit (from 1000 to n)
num_cells = len(graph)
n = int(num_cells ** 0.5)
sys.setrecursionlimit(2 * num_cells)

# part 1
grid = build_lighting_system(graph)
print(grid[n // 2][n // 2])

# part 2
r1, c1 = find_coord("1", grid)
r2, c2 = find_coord("2", grid)

rr1, cc1 = coords[0]
rr2, cc2 = coords[1]

switch_pos = False
if (abs(r1 - r2) != abs(rr1 - rr2)):
    coords[0] = [coords[0][1], coords[0][0]]
    coords[1] = [coords[1][1], coords[1][0]]
    coords[2] = [coords[2][1], coords[2][0]]
    switch_pos = True

    # redefine
    rr1, cc1 = coords[0]
    rr2, cc2 = coords[1]

r3, c3 = find_coord(target, grid)
dr, dc = abs(r3 - r1), abs(c3 - c1)

sign = lambda a: 1 if a >= 0 else -1
dr = (1 if sign(r3 - r1) == sign(r2 - r1) else -1) * sign(rr2 - rr1) * abs(r3 - r1)
dc = (1 if sign(c3 - c1) == sign(c2 - c1) else -1) * sign(cc2 - cc1) * abs(c3 - c1)

transformed_pos = (coords[0][0] + dr, coords[0][1] + dc)
print(transformed_pos if not switch_pos else (transformed_pos[1], transformed_pos[0]))
