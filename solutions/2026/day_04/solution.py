# description: https://adventofcode.com/2026/day/4
# explanation: https://advent-of-code.xavd.id/writeups/2026/day/4/


from itertools import cycle, product
from typing import TYPE_CHECKING

from solutions.base import StrSplitSolution, answer

if TYPE_CHECKING:
    from collections.abc import Iterable


def can_produce(instructions: Iterable[str], barcode: str) -> bool:
    return all(
        True if r == "?" else l == r for l, r in zip(cycle(instructions), barcode)
    )


class Solution(StrSplitSolution):
    _year = 2026
    _day = 4

    @answer(8117)
    def part_1(self) -> int:
        """
        Try every input string and see if it matches
        """
        total = 0
        for line in self.input:
            letters = set(line)

            # in each of these cases, a single letter repeated will work
            if len(letters) == 1 or (len(letters) == 2 and "?" in letters):
                total += 1
                continue

            # generate every combination and see if it matches
            for size in range(2, len(line) + 1):
                if any(
                    can_produce(attempt, line)
                    for attempt in product(letters - {"?"}, repeat=size)
                ):
                    total += size
                    break

            else:
                raise ValueError("unable to match!")

        return total

    def part_2(self):
        pass
