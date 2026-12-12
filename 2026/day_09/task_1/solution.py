UP = 1
DOWN = 2
LEFT = 3
RIGHT = 4
DIRECTIONS = [UP, DOWN, LEFT, RIGHT]

DAMAGED = "."
BLOCKED = "#"


class Trace:
    def __init__(self, from_dir: int, to_dir: int):
        for d in [from_dir, to_dir]:
            if d not in DIRECTIONS:
                raise ValueError(f"'{d}' is not a valid direction")
        if from_dir == to_dir:
            raise ValueError("Trace directions must be unique")
        if from_dir < to_dir:
            self.directions = (from_dir, to_dir)
        else:
            self.directions = (to_dir, from_dir)

    @classmethod
    def from_char(cls, char: str) -> "Trace":
        match char:
            case "|":
                return Trace(UP, DOWN)
            case "-":
                return Trace(LEFT, RIGHT)
            case "F":
                return Trace(DOWN, RIGHT)
            case "7":
                return Trace(DOWN, LEFT)
            case "L":
                return Trace(UP, RIGHT)
            case "J":
                return Trace(UP, LEFT)
        raise ValueError(f"Invalid trace: {char}")

    def __str__(self) -> str:
        match self.directions:
            case (UP, DOWN):
                return "|"
            case (LEFT, RIGHT):
                return "-"
            case (DOWN, RIGHT):
                return "F"
            case (DOWN, LEFT):
                return "7"
            case (UP, RIGHT):
                return "L"
            case (UP, LEFT):
                return "J"

    def print_time(self) -> int:
        match self.directions:
            case (UP, DOWN):
                return 2
            case (LEFT, RIGHT):
                return 3
            case (DOWN, RIGHT):
                return 5
            case (DOWN, LEFT):
                return 7
            case (UP, RIGHT):
                return 11
            case (UP, LEFT):
                return 13


class Grid:
    def __init__(self, rows: int, columns: int):
        self._data = [False] * rows * columns
        self.rows = rows
        self.columns = columns

    def get(self, row: int, column: int) -> Trace | bool | None:
        if 0 <= row < self.rows and 0 <= column < self.columns:
            return self._data[self.columns * row + column]
        return None

    def set(self, row: int, column: int, value: Trace | bool):
        self._data[self.columns * row + column] = value


def read_pcb(input: str) -> Grid:
    # reads the input into a Grid with types Trace | bool
    # Traces repesent placed traces connecting two neighbors
    # booleans can be interpreted as 'is damaged' (blocked if False)
    lines = input.splitlines()
    grid = Grid(len(lines), len(lines[0]))
    for row, ln in enumerate(lines):
        for col, char in enumerate(ln):
            if char == DAMAGED:
                grid.set(row, col, True)
            elif char == BLOCKED:
                grid.set(row, col, False)
            else:
                grid.set(row, col, Trace.from_char(char))
    return grid


def find_possible(pcb: Grid, row: int, col: int) -> list[int]:
    result = []

    return result


def find_impossible(pcb: Grid, row: int, col: int) -> list[int]:
    result = []
    return result


def result(input_file: str) -> int:
    pcb = read_pcb(input_file)
    is_done = False

    while not is_done:
        is_done = True
        for row in range(pcb.rows):
            for col in range(pcb.columns):
                value = pcb.get(row, col)
                if not (isinstance(value, bool) and value):
                    continue

                possible = find_possible(pcb, row, col)
                if len(possible) == 2:
                    pcb.set(row, col, Trace(possible[0], possible[1]))
                    is_done = False
                    continue

                impossible = find_impossible(pcb, row, col)
                if len(impossible) == 2:
                    possible = [d for d in DIRECTIONS if d not in impossible]
                    pcb.set(row, col, Trace(possible[0], possible[1]))
                    is_done = False
                    continue

    return 123


def solve(input_file: str) -> str:
    return f"It would take {result(input_file)} microseconds to print a partially-repaired mainboard."
