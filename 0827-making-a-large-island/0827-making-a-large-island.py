from typing import List

class DSU:
    def __init__(self, n):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        x_root = self.find(x)
        y_root = self.find(y)
        if x_root == y_root:
            return False
        if self.size[x_root] < self.size[y_root]:
            x_root, y_root = y_root, x_root
        self.parent[y_root] = x_root
        self.size[x_root] += self.size[y_root]
        return True


class Solution:
    def largestIsland(self, grid: List[List[int]]) -> int:
        n = len(grid)
        cnt = 0
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1 :
                    cnt += 1
        if cnt == n*n :
            return cnt

        dsu = DSU(n * n)
        directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        # Step 1: Union all 1s
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 1:
                    for dx, dy in directions:
                        ni, nj = i + dx, j + dy
                        if 0 <= ni < n and 0 <= nj < n and grid[ni][nj] == 1:
                            dsu.union(i * n + j, ni * n + nj)

        # Step 2: Try flipping each 0 to 1 and calculate possible size
        max_size = 0
        for i in range(n):
            for j in range(n):
                if grid[i][j] == 0:
                    components = set()
                    for dx, dy in directions:
                        ni, nj = i + dx, j + dy
                        if 0 <= ni < n and 0 <= nj < n and grid[ni][nj] == 1:
                            comp_id = dsu.find(ni * n + nj)
                            components.add(comp_id)
                    size = 1  # flip this 0 to 1
                    for comp in components:
                        size += dsu.size[comp]
                    max_size = max(max_size, size)

        # Step 3: In case no zero is flipped (grid full of 1s)
        # for i in range(n * n):
        #     if dsu.find(i) == i:  # only consider component roots
        #         max_size = max(max_size, dsu.size[i])

        return max_size
