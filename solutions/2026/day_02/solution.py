# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/2

from collections import Counter

from ...base import TextSolution, answer


class Solution(TextSolution):
    _year = 2026
    _day = 2

    waypoints = "roygbvroygbv"

    def get_distance(self, path: str):
        distance = 0
        current_pos = "r"
        for point in path:
            start = self.waypoints.index(current_pos)
            next_points = self.waypoints[start + 1 :]
            distance += next_points.index(point) + 1
            current_pos = point
        return distance

    @answer(3315)
    def part_1(self) -> int:
        return self.get_distance(self.input)

    @answer(5407)
    def part_2(self) -> int:
        counter = Counter(self.input)
        new_input = (
            "r" * counter["r"]
            + "v" * counter["v"]
            + "b" * counter["b"]
            + "g" * counter["g"]
            + "y" * counter["y"]
            + "o" * counter["o"]
        )
        return self.get_distance(new_input)

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
