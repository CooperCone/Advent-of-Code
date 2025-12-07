from argparse import ArgumentParser
from pathlib import Path
from queue import Queue

def get_input(file_name):
    with open(Path(__file__).parent / file_name) as f:
        all_lines = f.readlines()
        return [list(line.rstrip()) for line in all_lines]


def puzzle1(is_test):
    filename = "test.txt" if is_test else "1.txt"
    puzzle_input = get_input(filename)

    start = None

    for y in range(len(puzzle_input)):
        for x in range(len(puzzle_input[0])):
            if puzzle_input[y][x] == "S":
                start = (x, y)
                break
        if start:
            break

    visited = set()
    splits = set()

    puzzle_input[y][x] = "."

    frontier = Queue()
    frontier.put(start)

    while not frontier.empty():
        x, y = frontier.get()

        if (x, y) in visited:
            continue

        visited.add((x, y))

        if y >= len(puzzle_input):
            continue

        if puzzle_input[y][x] == ".":
            frontier.put((x, y + 1))

        elif puzzle_input[y][x] == "^":
            frontier.put((x - 1, y))
            frontier.put((x + 1, y))
            splits.add((x, y))

    print("Total splits", len(splits))


def num_paths(puzzle_input, memo, start):
    if start in memo:
        return memo[start]

    visited = set()

    frontier = Queue()
    frontier.put(start)

    while not frontier.empty():
        x, y = frontier.get()

        if (x, y) in visited:
            continue

        visited.add((x, y))

        if y >= len(puzzle_input):
            memo[start] = 1
            return 1

        if puzzle_input[y][x] == ".":
            frontier.put((x, y + 1))

        elif puzzle_input[y][x] == "^":
            left = num_paths(puzzle_input, memo, (x - 1, y))
            right = num_paths(puzzle_input, memo, (x + 1, y))
            memo[start] = left + right
            return left + right


def puzzle2(is_test):
    filename = "test.txt" if is_test else "1.txt"
    puzzle_input = get_input(filename)

    start = None

    for y in range(len(puzzle_input)):
        for x in range(len(puzzle_input[0])):
            if puzzle_input[y][x] == "S":
                start = (x, y)
                break
        if start:
            break

    puzzle_input[start[1]][start[0]] = "."

    num_timelines = num_paths(puzzle_input, {}, start)

    print("Num Timelines", num_timelines)


def day07():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=int, choices=[1, 2])
    parser.add_argument("--test", default=False, action="store_true")
    args = parser.parse_args()

    if args.puzzle == 1:
        puzzle1(args.test)
    else:
        puzzle2(args.test)
