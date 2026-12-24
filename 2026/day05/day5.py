import sys

fp = sys.argv[1]

with open(fp, 'r') as f:
    input = f.read().strip()


def handle_button(register: str, button: str) -> str:
    if button == "oct":
        return oct(int(register))[2:]

    if button == "bksp":
        return register[:-1] or "0"

    if "->" in button:
        a, b = button.split("->")
        new = register.replace(a, b)
        return new.removeprefix("0") or "0"

    if button.startswith("*"):
        return str(int(register) * int(button[1:]))

    if button.startswith("/"):
        return str(int(register) // int(button[1:]))

    return (register + button).removeprefix("0") or "0"


def traverse(
    instructions: list[str],
    register_limit: int = 4,
    depth: int = 3
):
    all_seen: set[int] = {0}

    def helper(prev_seen: set[int]):
        nonlocal depth
        if depth == 0:
            return
        depth -= 1

        new_seen: set[int] = set()
        for num in prev_seen:
            for button in instructions:
                new_reg = handle_button(str(num), button)
                if len(new_reg) > register_limit:
                    continue

                if int(new_reg) in all_seen:
                    continue
                new_seen.add(int(new_reg))

        if new_seen:
            all_seen.update(new_seen)
            helper(new_seen)

    helper({0})
    return all_seen


def part1(instructions):
    seen = traverse(instructions, register_limit=float("inf"), depth=3)

    ans = 0
    for num in seen:
        ans += num
    return ans


def part2(instructions):
    seen = traverse(instructions, depth=float("inf"))

    ans = 0
    for num in seen:
        ans += num
    return ans


instructions = input.strip('[]').split('] [')
print(part1(instructions))
print(part2(instructions))
