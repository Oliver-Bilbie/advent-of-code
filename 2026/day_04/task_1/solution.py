MISSING = "?"


def result(input_file: str) -> int:
    return sum(min_instructions(ln) for ln in input_file.splitlines())


def min_instructions(barcode: str) -> int:
    for size in range(1, len(barcode) + 1):
        window = list(barcode[:size])
        for i in range(size, len(barcode)):
            slot = i % size

            if window[slot] == MISSING:
                window[slot] = barcode[i]

            elif barcode[i] != MISSING and barcode[i] != window[slot]:
                break

        else:
            return size

    raise AssertionError("an instruction window should exist")


def solve(input_file: str) -> str:
    return f"{result(input_file)} instructions are required"
