from collections import Counter


def color_id(color: str) -> int:
    match color:
        case "r":
            return 0
        case "o":
            return 1
        case "y":
            return 2
        case "g":
            return 3
        case "b":
            return 4
        case "v":
            return 5
        case _:
            raise ValueError(f"Invalid color: {color}")


def result(input_file: str) -> int:
    TOTAL_COLORS = 6
    position = color_id("r")
    distance = 0
    counts = Counter(map(color_id, input_file.strip()))

    for _ in input_file.strip():
        for i in range(TOTAL_COLORS):
            next = (position - i) % TOTAL_COLORS

            if counts[next] > 0:
                counts[next] -= 1
                position = next
                distance += TOTAL_COLORS - i
                break

    return distance


def solve(input_file: str) -> str:
    return f"The robot will travel {result(input_file)} units"
