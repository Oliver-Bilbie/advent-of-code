from enum import Enum


class LocationType(Enum):
    EXACT = 0
    RELATIVE = 1
    BETWEEN = 2


class Location:
    def __init__(self, type: LocationType, **kwargs):
        self.type = type
        self.position = None
        match type:
            case LocationType.EXACT:
                self.position = kwargs["position"]
            case LocationType.RELATIVE:
                self.base = kwargs["base"]
                self.offset = kwargs["offset"]
            case LocationType.BETWEEN:
                self.start = kwargs["start"]
                self.end = kwargs["end"]
            case _:
                raise ValueError("Invalid location type")

    @classmethod
    def from_str(cls, input: str) -> "Location":
        parts = input.split(" ")
        match parts[0]:
            case "at":
                x, y = parts[1].split(",", maxsplit=1)
                return Location(LocationType.EXACT, position=(int(x), int(y)))
            case "between":
                return Location(LocationType.BETWEEN, start=parts[1], end=parts[3])
            case _:
                if parts[1] != "from":
                    raise ValueError("Invalid instruction string")
                x, y = parts[0].split(",", maxsplit=1)
                return Location(
                    LocationType.RELATIVE, base=parts[2], offset=(int(x), int(y))
                )


def get_location(target: str, locations: dict[str, Location]) -> tuple[int, int]:
    val = locations[target]
    if val.position is not None:
        return val.position

    match val.type:
        case LocationType.RELATIVE:
            base = get_location(val.base, locations)
            pos = (base[0] + val.offset[0], base[1] + val.offset[1])
            val.position = pos
            return pos

        case LocationType.BETWEEN:
            start = get_location(val.start, locations)
            end = get_location(val.end, locations)
            pos = ((start[0] + end[0]) // 2, (start[1] + end[1]) // 2)
            val.position = pos
            return pos

    raise ValueError("Invalid location data")


def result(input_file: str) -> str:
    locations = {}
    for ln in input_file.splitlines():
        name, instruction = ln.split(" is ", maxsplit=1)
        locations[name] = Location.from_str(instruction)

    shovel = get_location("SHOVEL", locations)
    return f"{shovel[0]},{shovel[1]}"


def solve(input_file: str) -> str:
    return f"The shovel is located at: {result(input_file)}"
