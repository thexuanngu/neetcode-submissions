class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        def dfs(chests):
            steps = 1
            visited = set(chests)
            q = chests.copy()
            while q:
                nextLevel = []
                while q:
                    i, j = q.pop()

                    for ni, nj in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
                        if (ni, nj) not in visited:
                            if 0 <= ni < len(grid) and 0 <= nj < len(grid[0]):
                                if steps < grid[ni][nj]:
                                    visited.add((ni, nj))
                                    nextLevel.append((ni, nj))
                                    grid[ni][nj] = steps
                q = nextLevel
                steps += 1

        treasure_chests = []
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 0:
                    treasure_chests.append((i, j))
        dfs(treasure_chests)
        