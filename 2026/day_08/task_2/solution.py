import math


def find_n(position: int, seed_len: int) -> int:
    # find which block of N contains a given position (1-indexed)
    # f(n) = n^2/2 - n/2 + SEED_LEN + 1
    if position <= seed_len:
        return 0
    return int(0.5 + math.sqrt(0.25 - 2 * (seed_len + 1 - position)))


def n_offset(position: int, n: int, seed_len: int) -> int:
    # find the offset of the position from the start of a block of N
    n_start = (n * n - n + 2 * seed_len + 2) // 2
    result = position - n_start
    return result


def ith_char(position: int, seed: str) -> str:
    # keep reducing i to an equivalent value until it falls within the seed
    # return the corresponding seed character
    n = find_n(position, len(seed))
    i = 2 * n - 1 - n_offset(position, n, len(seed))
    while i > len(seed):
        n = find_n(i, len(seed))
        i = 2 * n - 1 - n_offset(i, n, len(seed))
    return seed[i - 1]


def result(input_file: str) -> str:
    lines = input_file.splitlines()
    seed = lines[0].split(" ")[1]
    pwd_start = int(lines[1].split(" ")[2]) + 100000000000000
    pwd_len = int(lines[2].split(" ")[2])

    pwd = map(lambda p: ith_char(p, seed), range(pwd_start, pwd_start + pwd_len))
    return "".join(pwd)


def solve(input_file: str) -> str:
    return f"The password is actually: {result(input_file)}"
