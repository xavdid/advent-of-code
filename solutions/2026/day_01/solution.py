# description: https://adventofcode.com/2026/day/1
# explanation: https://advent-of-code.xavd.id/writeups/2026/day/1/

from collections import Counter
from math import prod

from solutions.base import IntSplitSolution, answer


def multiply_counts(l: list[tuple[int, int]]) -> int:
    return prod(num for num, _ in l)


class Solution(IntSplitSolution):
    _year = 2026
    _day = 1

    @answer((41573070, 171338496))
    def solve(self) -> tuple[int, int]:
        counts = Counter(self.input).most_common()

        return multiply_counts(counts[:3]), multiply_counts(counts[-3:])
