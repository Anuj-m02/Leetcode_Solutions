from functools import cache


class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        n = len(stones)

        @cache
        def dfs(i: int, diff: int) -> int:
            if i == n:
                return abs(diff)

            add_stone = dfs(i + 1, diff + stones[i])
            sub_stone = dfs(i + 1, diff - stones[i])
            return min(add_stone, sub_stone)

        return dfs(0, 0)