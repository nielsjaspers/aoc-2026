import argparse


def solve():
    parser = argparse.ArgumentParser()
    parser.add_argument("--test", action="store_true", help="Use test.txt")
    parser.add_argument("--puzzle", action="store_true", help="Use puzzle.txt")
    args = parser.parse_args()

    if args.test == args.puzzle:
        parser.error("specify exactly one of --test or --puzzle")


    input_path = "day1/input/test.txt" if args.test else "day1/input/puzzle.txt"
    data = split(input_path)

    # loop through data array, map and count each id, increase id count if another is found
    map = {}
    for id in data:
        if id in map:
            map[id] += 1
        else:
            map[id] = 1

    # print(map)

    # sort map by value, ascending, and return only the keys as integers
    sorted_ids = [
        int(id) for id, count in sorted(map.items(), key=lambda x: x[1], reverse=False)
    ]
    # print(f"sorted ids: {sorted_ids}")

    # get product of highest three ids
    product = 1
    for i in range(min(3, len(sorted_ids))):
        product *= sorted_ids[i]
    print(f"product highest three ids: {product}")


def split(in_path: str) -> list[str]:
    with open(in_path, "r") as f:
        return f.read().splitlines()


solve()
