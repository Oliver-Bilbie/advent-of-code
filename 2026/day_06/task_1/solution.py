from collections import defaultdict


def result(input_file: str) -> int:
    graph = read_graph(input_file)
    head = find_corner(graph)

    prev_nodes = []
    diagonal = [head]

    # keep moving diagonally (to the two unvisited neighbors, then to their shared neighbor)
    # to find the full diagonal. Once we reach the opposite corner, return the middle element.
    while True:
        nodes = [n for n in graph[head] if n not in prev_nodes]
        if len(nodes) == 0:
            break
        prev_nodes = nodes
        n1, n2 = graph[nodes[0]] & graph[nodes[1]]
        head = n1 if n2 == head else n2
        diagonal.append(head)

    return diagonal[len(diagonal) // 2]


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


def solve(input_file: str) -> str:
    return f"The result is: {result(input_file)}"
