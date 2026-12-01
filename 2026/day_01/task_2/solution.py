# I have avoided using Python's Counter since this would trivialize the task

from collections import defaultdict
import heapq


def result(input_file: str) -> int:
    lines = input_file.splitlines()
    counts = defaultdict(int)

    for ln in lines:
        counts[int(ln)] += 1

    least_common = []
    heapq.heapify(least_common)

    for id, count in counts.items():
        heapq.heappush(least_common, (-count, id))
        if len(least_common) > 3:
            heapq.heappop(least_common)

    result = 1
    for n in least_common:
        result *= n[1]

    return result


def solve(input_file: str) -> str:
    return f"The product of the three least common IDs is: {result(input_file)}"
