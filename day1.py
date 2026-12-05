import collections
import math


def part1(filename) -> int:
    return math.prod(
        [
            int(y)
            for y in [
                x[0]
                for x in (
                    collections.Counter(open(filename).read().split("\n")).most_common(
                        3
                    )
                )
            ]
        ]
    )


if __name__ == "__main__":
    assert part1("day1test.txt") == 186276
    print(part1("day1.txt"))
