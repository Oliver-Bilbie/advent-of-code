from typing import Callable
import re

MAX_VALUE = 9999


def result(input_file: str) -> int:
    buttons = list(map(read_button, re.findall(r"\[(.*?)\]", input_file)))
    results = dfs(buttons)
    return sum(results)


def dfs(buttons: list[Callable[[int], int]]) -> set[int]:
    results = set()
    stack = [0]

    while stack:
        n = stack.pop()
        if n > MAX_VALUE or n in results:
            continue
        results.add(n)
        for btn in buttons:
            stack.append(btn(n))

    return results


def read_button(btn: str) -> Callable[[int], int]:
    if btn == "oct":
        return as_octal
    if btn == "bksp":
        return lambda n: n // 10
    if btn.isdecimal():
        return lambda n: n * 10 + int(btn)
    if btn[0] == "*":
        return lambda n: n * int(btn[1:])
    if btn[0] == "/":
        return lambda n: n // int(btn[1:])
    if "->" in btn:
        source, target = btn.split("->", 1)
        return lambda n: replace(n, int(source), int(target))

    raise ValueError(f"Invalid button: {btn}")


def as_octal(n: int) -> int:
    result = 0
    place = 1
    while n > 0:
        result += (n % 8) * place
        n //= 8
        place *= 10
    return result


def replace(n: int, source: int, target: int) -> int:
    if n == 0 and source == 0:
        return target

    result = 0
    place = 1
    while n > 0:
        current = n % 10
        if current == source:
            current = target
        result += current * place
        n //= 10
        place *= 10
    return result


def solve(input_file: str) -> str:
    return f"The sum of every number reachable in at most three button presses is {result(input_file)}"
