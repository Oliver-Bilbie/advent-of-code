# I have avoided using Python's Counter since this would trivialize the task

from collections import defaultdict
import heapq


def result(input_file: str) -> int:
    lines = input_file.splitlines()
    counts = defaultdict(int)

    for ln in lines:
        counts[int(ln)] += 1

    most_common = []
    heapq.heapify(most_common)

    for id, count in counts.items():
        heapq.heappush(most_common, (count, id))
        if len(most_common) > 3:
            heapq.heappop(most_common)

    result = 1
    for n in most_common:
        result *= n[1]

    return result


def solve(input_file: str) -> str:
    return f"The product of the three most common IDs is: {result(input_file)}"
