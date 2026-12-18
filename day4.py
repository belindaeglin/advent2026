import re
from textwrap import wrap


def format_input(filename: str) -> list[str]:
    with open(filename) as f:
        return f.read().replace("?", "x").split("\n")


def find_match(filename: str) -> int:
    inputs = format_input(filename)

    result = {}

    for input in inputs:
        result[input] = len(input)

        for i in range(1, len(input)):
            working = wrap(input, i)
            tmp = input

            if len(working[-1]) != i:
                tmp += "x" * (i - len(working[-1]))
                working[-1] = working[-1] + "x" * (i - len(working[-1]))

            print(f"{working=}")
            # everything fine, just return!
            if len(set(working)) == 1:
                result[input] = i
                break

            non_wild = [x for x in set(working) if "x" not in x]
            print(f"{tmp=}")
            if len(non_wild) == 1 and re.match(create_regex(non_wild[0]), tmp):
                result[input] = i
                break

            elif len(non_wild) == 0:
                try:
                    for j in working:
                        assert re.match(create_regex(j), tmp)

                    result[input] = i
                    break
                except AssertionError:
                    print("not her e please")

    print(result)
    return sum(result.values())


def create_regex(input: str) -> str:
    print(input)
    # print("^((" + r"|x)(".join(list(input.replace("x", "r|o|y|g|b|v"))) + "|x))+$")
    x = "^((" + r"|x)(".join(list(input)) + "|x))+$"
    y = x.replace("x|x", "r|o|y|b|g|v|x")
    print(f"{x=}, {y=}")
    return y


if __name__ == "__main__":
    assert find_match("day4test.txt") == 16
    print(
        {
            "rgbrgbrgbr": 3,
            "?rv": 2,
            "o??v???y": 5,
            "??bg?v??": 4,
            "??b?????": 1,
            "???": 1,
        }
    )
    print(find_match("day4.txt"))
