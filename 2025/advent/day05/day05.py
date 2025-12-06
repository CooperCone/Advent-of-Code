from argparse import ArgumentParser
from pathlib import Path

def get_input(file_name):
    with open(Path(__file__).parent / file_name) as f:
        lines = [x.strip() for x in f.readlines()]
        idx = lines.index("")
        fresh_range_lines = lines[:idx]
        ingredient_lines = lines[idx + 1:]

        fresh_ranges = []

        for range in fresh_range_lines:
            left, right = range.split("-")
            fresh_ranges.append((int(left), int(right)))

        ingredients = [int(x) for x in ingredient_lines]

        return fresh_ranges, ingredients


def puzzle1(is_test):
    filename = "test.txt" if is_test else "1.txt"
    fresh_ranges, ingredients = get_input(filename)

    num_fresh = 0

    for ingredient in ingredients:
        for range_min, range_max in fresh_ranges:
            if ingredient >= range_min and ingredient <= range_max:
                num_fresh += 1
                break

    print("Num Fresh:", num_fresh)


def puzzle2(is_test):
    filename = "test.txt" if is_test else "1.txt"
    fresh_ranges, ingredients = get_input(filename)

    absolute_min = 99999999999999999999999999999
    absolute_max = -1

    for range_min, range_max in fresh_ranges:
        if range_min < absolute_min:
            absolute_min = range_min
        if range_max > absolute_max:
            absolute_max = range_max

    num_spoiled = 0

    i = absolute_min

    while i < absolute_max:
        is_fresh = False

        for range_min, range_max in fresh_ranges:
            if i >= range_min and i <= range_max:
                is_fresh = True
                i = range_max + 1
                break

        if not is_fresh:
            # find next fresh range
            next_min = 9999999999999999999999999999999

            for fresh_range in fresh_ranges:
                if fresh_range[0] < next_min and fresh_range[0] > i:
                    next_min = fresh_range[0]

            num_spoiled += next_min - i
            i = next_min

    total_fresh = absolute_max - absolute_min - num_spoiled + 1

    print("Total Fresh:", total_fresh)


def day05():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=int, choices=[1, 2])
    parser.add_argument("--test", default=False, action="store_true")
    args = parser.parse_args()

    if args.puzzle == 1:
        puzzle1(args.test)
    else:
        puzzle2(args.test)