filename = "input.txt"

def solve1():
    with open(filename, "r") as f:
        data = f.read().strip()

    chars = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5,
    }

    pos = 0

    for char in data:
        current = pos % 6

        if current == chars[char]:
            pos += 6
        else:
            pos += (chars[char] - current) % 6

    print("Solve 1:", pos)


def solve2():
    with open(filename, "r") as f:
        data = f.read().strip()

    counts = {}

    for char in data:
        if char in counts:
            counts[char] += 1
        else:
            counts[char] = 1

    data = ""
    if "r" in counts:
        data += "r" * counts["r"]
    if "v" in counts:
        data += "v" * counts["v"]
    if "b" in counts:
        data += "b" * counts["b"]
    if "g" in counts:
        data += "g" * counts["g"]
    if "y" in counts:
        data += "y" * counts["y"]
    if "o" in counts:
        data += "o" * counts["o"]

    chars = {
        'r': 0,
        'o': 1,
        'y': 2,
        'g': 3,
        'b': 4,
        'v': 5,
    }

    pos = 0

    for char in data:
        current = pos % 6

        if current == chars[char]:
            pos += 6
        else:
            pos += (chars[char] - current) % 6

    print("Solve 2:", pos)


if __name__ == "__main__":
    solve1()
    solve2()
