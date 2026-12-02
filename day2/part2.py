from collections import Counter


def get_input() -> str:
    line: str = ""
    with open("day2/input/input", "r") as f:
       line = f.read()

    return line

def solve(program: str) -> int:
    colors = "roygbv"
    program = program.replace("\n", "")
    remaining = Counter(program)
    distance = 0
    current_index = colors.index("r")

    for _ in program:
        best_step = 0
        best_index = current_index

        for color, count in remaining.items():
            if count == 0:
                continue

            target_index = colors.index(color)
            step = target_index - current_index
            if step <= 0:
                step += len(colors)

            if step > best_step:
                best_step = step
                best_index = target_index

        remaining[colors[best_index]] -= 1
        distance += best_step
        current_index = best_index

    return distance


examples = ("rybryb", "vrvbvg", "groovyyoyo", "roygbvroygbvroygbv")
for program in examples:
    print(solve(program))

print(solve(get_input()))
