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

    for color in input_file.strip():
        next = color_id(color)
        step = next - position
        if step <= 0:
            step += TOTAL_COLORS

        position = next
        distance += step

    return distance


def solve(input_file: str) -> str:
    return f"The robot will travel {result(input_file)} units"
