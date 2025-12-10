from argparse import ArgumentParser
from pathlib import Path
from queue import PriorityQueue
from math import dist, prod
from matplotlib import pyplot as plt
from mpl_toolkits.mplot3d import Axes3D



def get_input(file_name):
    with open(Path(__file__).parent / file_name) as f:
        all_lines = f.readlines()
        return [tuple([int(x) for x in line.strip().split(",")]) for line in all_lines]


def puzzle1(is_test):
    max_connections = 10 if is_test else 1000
    filename = "test.txt" if is_test else "1.txt"
    puzzle_input = get_input(filename)

    all_distances = PriorityQueue()

    for x in range(len(puzzle_input)):
        for y in range(x + 1, len(puzzle_input)):
            p1 = puzzle_input[x]
            p2 = puzzle_input[y]

            distance = dist(p1, p2)

            all_distances.put((distance, x, y, p1, p2))

    current_connections = 0
    all_connections = []

    while not all_distances.empty() and current_connections < max_connections:
        _, x, y, p1, p2 = all_distances.get()

        p1_set = -1
        p2_set = -1

        for i, connections in enumerate(all_connections):
            if p1 in connections:
                p1_set = i
            if p2 in connections:
                p2_set = i

        current_connections += 1

        if p1_set == p2_set and p1_set != -1:
            continue

        if p1_set == -1 and p2_set == -1:
            new_set = set()
            new_set.add(p1)
            new_set.add(p2)
            all_connections.append(new_set)

        elif p1_set == -1:
            all_connections[p2_set].add(p1)

        elif p2_set == -1:
            all_connections[p1_set].add(p2)

        else:
            s1 = all_connections[p1_set]
            s2 = all_connections[p2_set]

            all_connections.remove(s1)
            all_connections.remove(s2)

            all_connections.append(s1 | s2)

    max_three = sorted([len(x) for x in all_connections], reverse=True)[:3]

    print(f"Connections Product:", prod(max_three))


def puzzle2(is_test):
    filename = "test.txt" if is_test else "1.txt"
    puzzle_input = get_input(filename)

    all_distances = PriorityQueue()

    for x in range(len(puzzle_input)):
        for y in range(x + 1, len(puzzle_input)):
            p1 = puzzle_input[x]
            p2 = puzzle_input[y]

            distance = dist(p1, p2)

            all_distances.put((distance, x, y, p1, p2))

    current_connections = 0
    seen_nodes = set()
    all_connections = []

    while not all_distances.empty():
        if len(seen_nodes) == len(puzzle_input) and len(all_connections) == 1:
            break

        _, x, y, p1, p2 = all_distances.get()

        seen_nodes.add(p1)
        seen_nodes.add(p2)


        p1_set = -1
        p2_set = -1

        for i, connections in enumerate(all_connections):
            if p1 in connections:
                p1_set = i
            if p2 in connections:
                p2_set = i

        current_connections += 1

        if p1_set == p2_set and p1_set != -1:
            continue

        if p1_set == -1 and p2_set == -1:
            new_set = set()
            new_set.add(p1)
            new_set.add(p2)
            all_connections.append(new_set)

        elif p1_set == -1:
            all_connections[p2_set].add(p1)

        elif p2_set == -1:
            all_connections[p1_set].add(p2)

        else:
            s1 = all_connections[p1_set]
            s2 = all_connections[p2_set]

            all_connections.remove(s1)
            all_connections.remove(s2)

            all_connections.append(s1 | s2)

    print(f"Final Junction:", p1[0] * p2[0])


def day08():
    parser = ArgumentParser()
    parser.add_argument("puzzle", type=int, choices=[1, 2])
    parser.add_argument("--test", default=False, action="store_true")
    args = parser.parse_args()

    if args.puzzle == 1:
        puzzle1(args.test)
    else:
        puzzle2(args.test)
