import collections
import math
from operator import itemgetter
import heapq


class MoreCounter(collections.Counter):
    def __init_subclass__(cls):
        return super().__init_subclass__()

    def least_common(self, n=None):
        """List the n most common elements and their counts from the most
        common to the least.  If n is None, then list all element counts.

        >>> Counter('abracadabra').most_common(3)
        [('a', 5), ('b', 2), ('r', 2)]

        """
        # Emulate Bag.sortedByCount from Smalltalk
        if n is None:
            return sorted(self.items(), key=itemgetter(1), reverse=True)

        return heapq.nsmallest(n, self.items(), key=itemgetter(1))


def part1(filename) -> int:
    return math.prod(
        [
            int(y)
            for y in [
                x[0]
                for x in (
                    MoreCounter(open(filename).read().split("\n")).most_common(
                        3
                    )
                )
            ]
        ]
    )

def part2(filename) -> int:
    return math.prod(
        [
            int(y)
            for y in [
                x[0]
                for x in (
                    MoreCounter(open(filename).read().split("\n")).least_common(
                        3
                    )
                )
            ]
        ]
    )

if __name__ == "__main__":
    assert part1("day1test.txt") == 186276
    print(part1("day1.txt"))
    assert part2("day1test.txt") == 193050
    print(part2("day1.txt"))
