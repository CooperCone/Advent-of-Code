from argparse import ArgumentParser
from pathlib import Path

def get_input(file_name):
    with open(Path(__file__).parent / file_name) as f:
        lines = f.readlines()
        return [line.split() for line in lines]


def get_input2(file_name):
    with open(Path(__file__).parent / file_name) as f:
        return [line.rstrip() for line in f.readlines()]


def puzzle1(is_test):
    filename = "test.txt" if is_test else "1.txt"
    lines = get_input(filename)

    operations = lines[-1]

    lines = lines[:-1]
    lines = [list(row) for row in zip(*lines)]

    grand_total = 0

    for operation, line in zip(operations, lines):
        total = 0 if operation == "+" else 1

        for number in line:
            if operation == "+":
                total += int(number)
            elif operation == "*":
                total *= int(number)

        grand_total += total

    print("Grand Total", grand_total)


def puzzle2(is_test):
    filename = "test.txt" if is_test else "1.txt"
    lines = get_input2(filename)
    lines = [list(line) for line in lines]

    max_length = max([len(line) for line in lines])
    for line in lines:
        if len(line) < max_length:
            line.extend([' ' for i in range(max_length - len(line))])

    lines = [list(row) for row in zip(*lines)]

    problems = []

    i = 0

    while i < len(lines):
        operation = lines[i][-1]

        numbers = []

        while True:
            if i >= len(lines) or all([x == ' ' for x in lines[i]]):
                i += 1
                break

            number = 0

            for digit in lines[i][:-1]:
                if digit == ' ':
                    continue

                number *= 10
                number += int(digit)

            numbers.append(number)

            i += 1

        problems.append((operation, numbers))

    grand_total = 0

    for operation, numbers in problems:
        total = 0 if operation == "+" else 1

        for number in numbers:
            if operation == "+":
                total += number
            elif operation == "*":
                total *= number

        grand_total += total

    print("Grand Total:", grand_total)


def day06():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=int, choices=[1, 2])
    parser.add_argument("--test", default=False, action="store_true")
    args = parser.parse_args()

    if args.puzzle == 1:
        puzzle1(args.test)
    else:
        puzzle2(args.test)