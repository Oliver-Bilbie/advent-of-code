import math
from collections import defaultdict


class Grid:
    def __init__(self, rows: int, columns: int):
        self._data = [0] * rows * columns
        self.rows = rows
        self.columns = columns

    def get(self, row: int, column: int) -> int:
        return self._data[self.columns * row + column]

    def set(self, row: int, column: int, value: int):
        self._data[self.columns * row + column] = value

    def find(self, value: int) -> tuple[int, int]:
        i = self._data.index(value)
        return (i // self.columns, i % self.columns)

    def mirror(self):
        for row in range(self.rows // 2):
            for col in range(self.columns):
                mirror_row = self.rows - 1 - row
                swap = self.get(row, col)
                self.set(row, col, self.get(mirror_row, col))
                self.set(mirror_row, col, swap)

    def rotate(self):
        rotated = [0] * len(self._data)
        for row in range(self.rows):
            for col in range(self.columns):
                rotated[self.rows * col + self.rows - 1 - row] = self.get(row, col)
        self._data = rotated
        self.rows, self.columns = self.columns, self.rows


def read_graph(input_file: str) -> dict[int, set[int]]:
    graph = defaultdict(set)

    for ln in input_file.splitlines():
        v, n = ln.split("-", maxsplit=1)
        value = int(v)
        for neighbor in map(int, n.split(",")):
            graph[value].add(neighbor)
            graph[neighbor].add(value)

    return graph


def find_corner(graph: dict[int, set[int]]) -> int:
    # Find any node with exactly two neighbors
    for v, n in graph.items():
        if len(n) == 2:
            return v
    raise ValueError("The graph contains no corners")


def build_grid(graph: dict[int, set[int]]) -> Grid:
    length = int(math.sqrt(len(graph)))
    grid = Grid(length, length)

    # set an arbitrarily chosen corner as 0,0
    head = find_corner(graph)
    position = (0, 0)
    grid.set(position[0], position[1], head)
    visited = {head}

    # now fill in the edges
    for direction in [(0, 1), (1, 0), (0, -1), (-1, 0)]:
        for _ in range(length - 1):
            for v in graph[head]:
                if len(graph[v]) <= 3 and v not in visited:
                    head = v
                    break
            else:
                break
            position = (position[0] + direction[0], position[1] + direction[1])
            grid.set(position[0], position[1], head)
            visited.add(head)

    # ... and now the rest!
    for row in range(1, length - 1):
        for col in range(1, length - 1):
            n1 = graph[grid.get(row - 1, col)]
            n2 = graph[grid.get(row, col - 1)]
            (value,) = (n1 & n2) - visited
            grid.set(row, col, value)
            visited.add(value)

    return grid


def orient_grid(grid: Grid, positions: list[tuple[int, int]]):
    diff_12 = diff(positions[1], positions[0])
    diff_13 = diff(positions[2], positions[0])
    for _ in range(2):
        for _ in range(4):
            p1 = grid.find(1)
            p2 = grid.find(2)
            p3 = grid.find(3)
            if diff(p2, p1) == diff_12 and diff(p3, p1) == diff_13:
                return
            grid.rotate()
        grid.mirror()
    raise ValueError("A correct orientation was not found")


def diff(p1: tuple[int, int], p2: tuple[int, int]) -> tuple[int, int]:
    return (p2[0] - p1[0], p2[1] - p1[1])


def result(input_file: str, target: int, positions: list[tuple[int, int]]) -> str:
    graph = read_graph(input_file)
    grid = build_grid(graph)
    orient_grid(grid, positions)
    position = grid.find(target)
    offset = diff(grid.find(1), positions[0])
    return f"{position[0] + offset[0]},{position[1] + offset[1]}"


def solve(input_file: str) -> str:
    target = 2026
    positions = [(47, 30), (29, 59), (56, 35)]
    return f"The coordinates of the light with ID 2026 are {result(input_file, target, positions)}"
