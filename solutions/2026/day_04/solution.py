# description: https://adventofcode.com/2026/day/4
# explanation: https://advent-of-code.xavd.id/writeups/2026/day/4/


from itertools import batched, zip_longest

from solutions.base import StrSplitSolution, answer


def find_instruction_width(barcode: str) -> int:
    for width in range(1, len(barcode)):
        if all(
            len(s := set(letters)) == 1 or (len(s) == 2 and "?" in s)
            for letters in zip_longest(*batched(barcode, width), fillvalue="?")
        ):
            return width

    return len(barcode)


class Solution(StrSplitSolution):
    _year = 2026
    _day = 4

    @answer(8117)
    def part_1(self) -> int:
        return sum(map(find_instruction_width, self.input))

    @answer(1898)
    def part_2(self) -> int:
        return find_instruction_width("".join(self.input))
