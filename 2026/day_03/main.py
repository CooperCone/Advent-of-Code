filename = "input.txt"

def solve1():
    with open(filename, "r") as f:
        lines = f.readlines()
        lines = [line.strip() for line in lines]

    width = len(lines[0])
    height = len(lines)

    num_squares = 0

    for y in range(height):
        for x in range(width):

            if lines[y][x] == "#":
                diff = min(width - x, height - y)

                for offset in range(1, diff):
                    if lines[y + offset][x + offset] == "#" and \
                       lines[y + offset][x] == "#" and \
                       lines[y][x + offset] == "#":
                        num_squares += 1

    print("Solve 1:", num_squares)


def solve2():
    with open(filename, "r") as f:
        lines = f.readlines()
        lines = [line.strip() for line in lines]

    all_positions = set()

    width = len(lines[0])
    height = len(lines)

    for y in range(height):
        for x in range(width):
            if lines[y][x] == "#":
                all_positions.add((x, y))

    trees = list(all_positions)

    seen = set()

    num_squares = 0

    for tree_1 in range(len(trees)):
        tree_1_x, tree_1_y = trees[tree_1]

        for tree_2 in range(tree_1 + 1, len(trees)):
            tree_2_x, tree_2_y = trees[tree_2]

            diff_x = tree_2_x - tree_1_x
            diff_y = tree_2_y - tree_1_y

            if (tree_1_x - diff_y, tree_1_y + diff_x) in trees and \
               (tree_2_x - diff_y, tree_2_y + diff_x) in trees:

                square = sorted([(tree_1_x, tree_1_y), (tree_2_x, tree_2_y),
                          (tree_1_x - diff_y, tree_1_y + diff_x),
                          (tree_2_x - diff_y, tree_2_y + diff_x)])

                if tuple(square) not in seen:
                    seen.add(tuple(square))
                    num_squares += 1

            if (tree_1_x + diff_y, tree_1_y - diff_x) in trees and \
               (tree_2_x + diff_y, tree_2_y - diff_x) in trees:

                square = sorted([(tree_1_x, tree_1_y), (tree_2_x, tree_2_y),
                          (tree_1_x + diff_y, tree_1_y - diff_x),
                          (tree_2_x + diff_y, tree_2_y - diff_x)])

                if tuple(square) not in seen:
                    num_squares += 1
                    seen.add(tuple(square))

    print("Solve 2:", num_squares)


if __name__ == "__main__":
    solve1()
    solve2()

