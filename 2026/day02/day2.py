from collections import Counter
import sys

fp = sys.argv[1]

with open(fp, 'r') as f:
    input = f.read().strip().split()

color2idx = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}

def part1(program: str):
    curr_idx = 0
    for code in program:
        fro = curr_idx % len(color2idx)
        to = color2idx[code]
        if to <= fro:
            to += 6
        curr_idx += to - fro
    print(curr_idx)

def part2(program: str):
    counter = Counter(program)
    new_program = ["r" * counter["r"]]
    for color in reversed(color2idx):
        if color != "r":
            new_program.append(color * counter[color])
    new_program = "".join(new_program)
    part1(new_program)

for program in input:
    # part1(program)
    part2(program)
