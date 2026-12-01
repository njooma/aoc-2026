# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/1

from collections import Counter
from math import prod

from ...base import IntSplitSolution, answer


class Solution(IntSplitSolution):
    _year = 2026
    _day = 1

    @answer(60660620)
    def part_1(self) -> int:
        counter = Counter(self.input)
        return prod([idx for (idx, _) in counter.most_common(3)])

    @answer(506810304)
    def part_2(self) -> int:
        counter = Counter(self.input)
        return prod([idx for (idx, _) in counter.most_common()[-3:]])
