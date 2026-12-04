# Generated using @xavdid's AoC Python Template: https://github.com/xavdid/advent-of-code-python-template

# puzzle prompt: https://adventofcode.com/2026/day/3

from ...base import StrSplitSolution, answer


class Solution(StrSplitSolution):
    _year = 2026
    _day = 3

    @answer(347)
    def part_1(self) -> int:
        count = 0
        for idx, row in enumerate(self.input):
            for jdx, char in enumerate(row):
                if char == "#":
                    i = idx + 1
                    j = jdx + 1
                    while i < len(self.input) and j < len(self.input[i]):
                        if (
                            self.input[idx][j] == "#"
                            and self.input[i][jdx] == "#"
                            and self.input[i][j] == "#"
                        ):
                            count += 1
                        i += 1
                        j += 1
        return count

    @answer(1579)
    def part_2(self) -> int:
        def distance_coords(a: tuple[int, int], b: tuple[int, int]) -> tuple[int, int]:
            dx = b[0] - a[0]
            dy = b[1] - a[1]
            return (dx, dy)

        def distance(a: tuple[int, int], b: tuple[int, int]) -> int:
            dx, dy = distance_coords(a, b)
            return dx**2 + dy**2

        trees: list[tuple[int, int]] = []
        for idx, row in enumerate(self.input):
            for jdx, char in enumerate(row):
                if char == "#":
                    trees.append((idx, jdx))

        squares: list[list[tuple[int, int]]] = []
        for i in range(len(trees) - 1):
            curr = trees[i]
            for j in range(i + 1, len(trees)):
                nxt = trees[j]
                idx, jdx = distance_coords(curr, nxt)

                transform = (jdx, -idx)
                if jdx < 0:
                    transform = (-transform[0], -transform[1])
                curr_test = curr[0] + transform[0], curr[1] + transform[1]
                next_test = curr_test[0] + idx, curr_test[1] + jdx

                distances = {
                    distance(curr, nxt),
                    distance(curr_test, next_test),
                    distance(curr, curr_test),
                    distance(nxt, next_test),
                }
                to_add = sorted(
                    [curr, nxt, curr_test, next_test], key=lambda x: (x[0], x[1])
                )
                if (
                    curr_test in trees
                    and next_test in trees
                    and len(distances) == 1
                    and to_add not in squares
                ):
                    squares.append(to_add)

        return len(squares)

    # @answer((1234, 4567))
    # def solve(self) -> tuple[int, int]:
    #     pass
