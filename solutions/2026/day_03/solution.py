# description: https://adventofcode.com/2026/day/3
# explanation: https://advent-of-code.xavd.id/writeups/2026/day/3/

from solutions.base import StrSplitSolution, answer
from solutions.utils.graphs import parse_grid


class Solution(StrSplitSolution):
    _year = 2026
    _day = 3

    @answer(322)
    def part_1(self) -> int:
        forest = parse_grid(self.input, ignore_chars=".")

        total = 0
        assert len(self.input) == len(self.input[0]), "not a square forest"
        size = len(self.input)
        for row, col in forest:
            # check every possible square size that fits in the forest
            for d in range(1, size):
                if (
                    # bottom left
                    (row + d, col) not in forest
                    # top right
                    or (row, col + d) not in forest
                    # bottom right
                    or (row + d, col + d) not in forest
                ):
                    continue

                # if we didn't bail, it's a square!
                total += 1

        return total

    # @answer(1234)
    def part_2(self) -> int:
        pass

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
