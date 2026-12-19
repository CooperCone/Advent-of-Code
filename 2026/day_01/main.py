filename = "input.txt"

def solve1():
    with open(filename, "r") as f:
        lines = f.readlines()

    data = [int(x.strip()) for x in lines]

    counts = {}

    for number in data:
        if number in counts:
            counts[number] += 1
        else:
            counts[number] = 1

    sorted_numbers = sorted(counts.items(), key=lambda x: x[1])
    total = sorted_numbers[-1][0] * sorted_numbers[-2][0] * sorted_numbers[-3][0]
    print("Solve 1:", total)


def solve2():
    with open(filename, "r") as f:
        lines = f.readlines()

    data = [int(x.strip()) for x in lines]

    counts = {}

    for number in data:
        if number in counts:
            counts[number] += 1
        else:
            counts[number] = 1

    sorted_numbers = sorted(counts.items(), key=lambda x: x[1])
    total = sorted_numbers[0][0] * sorted_numbers[1][0] * sorted_numbers[2][0]
    print("Solve 2:", total)


if __name__ == "__main__":
    solve1()
    solve2()

