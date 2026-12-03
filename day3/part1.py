examples: list[tuple[list[str], int]] = [
    (
        [
            "#...#",
            ".....",
            ".....",
            ".....",
            "#...#",
        ],
        1,
    ),
    (
        [
            ".#..#",
            ".....",
            ".....",
            ".#..#",
            ".....",
        ],
        1,
    ),
    (
        [
            ".....",
            ".....",
            ".##..",
            ".##..",
            ".....",
        ],
        1,
    ),
    (
        [
            "#.###",
            ".##.#",
            "##.##",
            ".#.#.",
            ".##.#",
        ],
        1,
    ),
    (
        [
            "#..#",
            ".##.",
            ".##.",
            "#..#",
        ],
        2,
    ),
    (
        [
            "#...#",
            ".....",
            "..#.#",
            ".....",
            "#.#.#",
        ],
        2,
    ),
    (
        [
            "#...#..",
            ".......",
            "..#...#",
            ".......",
            "#...#..",
            ".......",
            "..#...#",
        ],
        2,
    ),
    (
        [
            ".##..",
            ".##.#",
            ".....",
            "#.##.",
            "..##.",
        ],
        2,
    ),
    (
        [
            "#.#.#",
            ".....",
            "#.#.#",
            ".....",
            "#.#.#",
        ],
        5,
    ),
    (
        [
            "#####",
            "#####",
            "#####",
            "#####",
            "#####",
        ],
        30,
    ),
]

def get_grid() -> list[str]:
    lines = []
    with open("day3/input/input", "r") as f:
       lines = f.read().splitlines()

    return lines

def solve(grid: list[str]) -> int:
    total = 0
    for i, row in enumerate(grid):
        for j, cell in enumerate(row):
            if cell != "#":
                continue
            found_a = (i, j)

            limit = min(len(grid) - i, len(row) - j)
            for offset in range(1, limit):
                found_d = (i + offset, j + offset)
                if grid[found_d[0]][found_d[1]] != "#":
                    continue

                candidate_b = (found_a[0], found_d[1])
                candidate_c = (found_d[0], found_a[1])
                if grid[candidate_b[0]][candidate_b[1]] == grid[candidate_c[0]][candidate_c[1]] == "#":
                    total += 1


    return total

for grid, expected in examples:
    assert solve(grid) == expected
    print(solve(grid))

print(solve(get_grid()))
