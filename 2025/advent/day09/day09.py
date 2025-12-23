from argparse import ArgumentParser
from pathlib import Path

def get_input(file_name):
    with open(Path(__file__).parent / file_name) as f:
        all_lines = f.readlines()
        return [tuple([int(x) for x in line.strip().split(",")]) for line in all_lines]


def puzzle1(is_test):
    filename = "test.txt" if is_test else "1.txt"
    puzzle_input = get_input(filename)

    max_area = 0

    for x in range(len(puzzle_input)):
        for y in range(x + 1, len(puzzle_input)):

            c1 = puzzle_input[x]
            c2 = puzzle_input[y]

            area = (abs(c1[0] - c2[0]) + 1) * (abs(c1[1] - c2[1]) + 1)

            if area > max_area:
                max_area = area

    print("Max Area", max_area)


def is_inside(lines, coord):
    winding_number = 0

    for p1, p2 in lines:
        if p1[0] == p2[0]:
            if coord[0] > p1[0]:
                winding_number -= 1
            if coord[0] < p1[0]:
                winding_number -= 1

        if p1[0] == p2[0]:
            if coord[0] > p1[0]:
                winding_number -= 1
            if coord[0] < p1[0]:
                winding_number -= 1
        if p1[




def puzzle2(is_test):
    filename = "test.txt" if is_test else "1.txt"
    puzzle_input = get_input(filename)

    max_area = 0

    for x in range(len(puzzle_input)):
        for y in range(x + 1, len(puzzle_input)):

            c1 = puzzle_input[x]
            c2 = puzzle_input[y]

            area = (abs(c1[0] - c2[0]) + 1) * (abs(c1[1] - c2[1]) + 1)

            if area > max_area:
                max_area = area

    print("Max Area", max_area)


def day09():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=int, choices=[1, 2])
    parser.add_argument("--test", default=False, action="store_true")
    args = parser.parse_args()

    if args.puzzle == 1:
        puzzle1(args.test)
    else:
        puzzle2(args.test)
