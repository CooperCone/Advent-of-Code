import sys
sys.setrecursionlimit(64*1024)

filename = "input.txt"


def validate_substitution(string: str, substr_len: int, substitution: int) -> bool:
    offset = substitution % substr_len
    num_substrs = (len(string) // substr_len) + 1

    for i in range(1, num_substrs):
        idx = substr_len * i + offset

        if idx >= len(string):
            break

        if string[idx] != "?" and string[idx] != string[substitution]:
            return False

    return True


def get_substitutions(string: str, idx: int) -> list[str]:
    substitutions = []

    for c in ["r", "o", "y", "g", "b", "v"]:
        substitutions.append(string[:idx] + c + string[idx + 1:])

    return substitutions


def validate_substring(string: str, substr_len: int, idx: int) -> bool:
    if idx == substr_len:
        return True

    if string[idx] == "?":
        substitutions = get_substitutions(string, idx)

        for new_str in substitutions:
            if validate_substitution(new_str, substr_len, idx):
                if validate_substring(new_str, substr_len, idx + 1):
                    return True

        return False

    else:
        if validate_substitution(string, substr_len, idx):
            return validate_substring(string, substr_len, idx + 1)

        return False


def calc_min_substr(string: str) -> int:
    for substr_len in range(1, len(string)):
        if validate_substring(string, substr_len, 0):
            return substr_len

    return len(string)


def solve1():
    with open(filename, "r") as f:
        lines = f.readlines()
        lines = [line.strip() for line in lines]

    total_instructions = 0

    for line in lines:
        total_instructions += calc_min_substr(line)

    print("Solve 1:", total_instructions)


def solve2():
    with open(filename, "r") as f:
        lines = f.readlines()
        lines = [line.strip() for line in lines]

    barcode = "".join(lines)

    print("Solve 2:", calc_min_substr(barcode))


if __name__ == "__main__":
    solve1()
    solve2()

