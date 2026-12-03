def result(input_file: str) -> int:
    trees = set()  # all tree positions - used to check if a location has a tree
    rows = []  # tree positions for each row - used for iteration

    for row, ln in enumerate(input_file.splitlines()):
        current_row = []
        for col, c in enumerate(ln):
            if c == "#":
                trees.add((row, col))
                current_row.append((row, col))
        rows.append(current_row)

    total = 0

    for row in rows:
        for i, top_left in enumerate(row[:-1]):
            for top_right in row[i + 1 :]:
                gap = top_right[1] - top_left[1]
                bottom_left = (top_left[0] + gap, top_left[1])
                bottom_right = (top_left[0] + gap, top_right[1])
                if bottom_left in trees and bottom_right in trees:
                    total += 1

    return total


def solve(input_file: str) -> str:
    return f"There are {result(input_file)} squares"
