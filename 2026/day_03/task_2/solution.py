def result(input_file: str) -> int:
    trees = set()  # tree positions

    for row, ln in enumerate(input_file.splitlines()):
        for col, c in enumerate(ln):
            if c == "#":
                trees.add((row, col))

    total = 0

    for top_left in trees:
        for top_right in trees:
            if top_left == top_right:
                continue

            gap = (top_right[0] - top_left[0], top_right[1] - top_left[1])
            if gap[0] < 0 or gap[1] <= 0:
                continue

            bottom_left = (top_left[0] + gap[1], top_left[1] - gap[0])
            bottom_right = (bottom_left[0] + gap[0], bottom_left[1] + gap[1])

            if bottom_left in trees and bottom_right in trees:
                total += 1

    return total


def solve(input_file: str) -> str:
    return f"There are {result(input_file)} squares"
