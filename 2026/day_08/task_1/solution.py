def extend(seed: str, min_len: int) -> str:
    result = list(seed)
    n = 1
    while len(result) < min_len:
        for i in range(n):
            result.append(result[2 * (n - 1) - i])
        n += 1
    return "".join(result)


def result(input_file: str) -> str:
    lines = input_file.splitlines()
    seed = lines[0].split(" ")[1]
    pwd_start = int(lines[1].split(" ")[2])
    pwd_len = int(lines[2].split(" ")[2])

    return extend(seed, pwd_start + pwd_len - 1)[
        pwd_start - 1 : pwd_start + pwd_len - 1
    ]


def solve(input_file: str) -> str:
    return f"The password is: {result(input_file)}"
