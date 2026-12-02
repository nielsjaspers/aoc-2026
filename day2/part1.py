def get_input() -> str:
    line: str = ""
    with open("day2/input/input", "r") as f:
       line = f.read()

    return line

def get_example_input() -> list[str]:
    lines = []
    with open("day2/input/example", "r") as f:
       lines = f.read().splitlines()

    return lines


def solve(input: str) -> int:
    colors = "roygbv"
    distance = 0
    char_list: list[str] = list(input)
    current_index = 0

    for char in char_list:
        if char == "\n":
            continue
        index = colors.index(char)
        step = index - current_index
        if step <= 0:
            distance += step + 6
        else:
            distance += step

        current_index = index

    return distance


example_input = get_example_input()
input = get_input()

for line in example_input:
    print(solve(line))

print(solve(input))
