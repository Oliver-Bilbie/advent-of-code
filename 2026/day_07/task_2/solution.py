# This part needed a completely different data-model than part 1.
# We now represent each input line as a linear equation, with variables
# on the LHS and a constant term on the RHS.


class Equation:
    def __init__(self, terms: dict[str, float], rhs: tuple[float, float]):
        self.terms = terms
        self.rhs = rhs

    @classmethod
    def from_line(cls, line: str) -> "Equation":
        def parse_terms(pairs: list[tuple[str, float]]) -> dict[str, float]:
            terms: dict[str, float] = {}
            for name, coeff in pairs:
                total = terms.get(name, 0) + coeff
                if total == 0:
                    terms.pop(name, None)
                else:
                    terms[name] = total
            return terms

        name, instruction = line.split(" is ", maxsplit=1)
        parts = instruction.split(" ")
        match parts[0]:
            case "at":
                x, y = parts[1].split(",", maxsplit=1)
                return cls({name: 1}, (int(x), int(y)))
            case "between":
                return cls(
                    parse_terms([(name, 2), (parts[1], -1), (parts[3], -1)]),
                    (0, 0),
                )
            case _:
                if parts[1] != "from":
                    raise ValueError(f"Invalid instruction string: {line}")
                x, y = parts[0].split(",", maxsplit=1)
                return cls(
                    parse_terms([(name, 1), (parts[2], -1)]),
                    (int(x), int(y)),
                )

    def eliminate(self, pivot: str, known: "Equation"):
        divisor = known.terms.get(pivot)
        if divisor is None or divisor == 0:
            return
        ratio = (self.terms.get(pivot) or 0) / divisor
        for term, coef in known.terms.items():
            result = (self.terms.get(term) or 0) - ratio * coef
            if result == 0:
                self.terms.pop(term, None)
            else:
                self.terms[term] = result

        self.rhs = (
            self.rhs[0] - ratio * known.rhs[0],
            self.rhs[1] - ratio * known.rhs[1],
        )


def result(input_file: str) -> str:
    solved = {}  # pivot name -> equation that owns it

    for line in input_file.splitlines():
        eq = Equation.from_line(line)

        for pivot, known in solved.items():
            eq.eliminate(pivot, known)

        if not eq.terms:
            continue

        pivot = next(iter(eq.terms))
        for known in solved.values():
            known.eliminate(pivot, eq)

        solved[pivot] = eq

    target = "X"
    row = solved[target]
    x = round(row.rhs[0] / row.terms[target])
    y = round(row.rhs[1] / row.terms[target])

    return f"{x},{y}"


def solve(input_file: str) -> str:
    return f"The barrel is located at: {result(input_file)}"
