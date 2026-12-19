import sys
sys.setrecursionlimit(64*1024)

filename = "input.txt"


def apply_operation(current_value: str, value: str) -> str:
    inner = value[1:-1]

    try:
        _ = int(inner)
        new_value = current_value + str(inner)

    except ValueError:
        pass

    if inner[0] == "*":
        try:
            new_value = str(int(current_value) * int(inner[1:]))
        except ValueError:
            pass

    if inner[0] == "/":
        try:
            new_value = str(int(current_value) // int(inner[1:]))
        except ValueError:
            pass

    if len(inner.split("->")) > 1:
        left, right = inner.split("->")
        new_value = current_value.replace(left, right)

    if inner == "oct":
        try:
            new_value = format(int(current_value), 'o')
        except ValueError:
            pass

    if inner == "bksp":
        new_value = current_value[:-1]

    if len(new_value) > 4:
        new_value = current_value

    return new_value


def apply_operations(current_value: str, all_operations: list[str], remaining: int) -> set[int]:
    if remaining == 0:
        return set()

    all_numbers = set()

    for operation in all_operations:
        new_value = apply_operation(current_value, operation)

        if new_value == "" or new_value == "0":
            continue

        all_numbers.add(int(new_value))

        sub_numbers = apply_operations(new_value, all_operations, remaining - 1)

        all_numbers |= sub_numbers

    return all_numbers


def apply_all_operations(all_operations: list[str]) -> set[int]:
    memo = set()

    def apply(current_value: str) -> set[int]:
        if current_value in memo:
            return set()

        memo.add(current_value)

        all_values = set()

        for operation in all_operations:
            new_value = apply_operation(current_value, operation)

            if new_value == "" or new_value == "0" or new_value == current_value:
                continue

            all_values.add(int(new_value))
            all_values |= apply(new_value)

        return all_values

    return apply("0")


def solve1():
    with open(filename, "r") as f:
        inputs = f.read().strip().split(" ")

    all_numbers = apply_operations("0", inputs, 3)

    print("Solve 1:", sum(all_numbers))


def solve2():
    with open(filename, "r") as f:
        inputs = f.read().strip().split(" ")

    all_numbers = apply_all_operations(inputs)

    print("Solve 2:", sum(all_numbers))


if __name__ == "__main__":
    solve1()
    solve2()

