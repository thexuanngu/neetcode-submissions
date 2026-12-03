class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        res = 0
        seen = set()

        def dfs(i, j):
            stack = [(i, j)]
            seen.add((i, j))
            while stack:
                i, j = stack.pop()
                for ni, nj in [(i+1, j), (i-1, j), (i, j+1), (i, j-1)]:
                    if 0 <= ni < len(grid) and 0 <= nj < len(grid[0]):
                        if (ni, nj) not in seen and grid[ni][nj] == '1':
                            seen.add((ni, nj))
                            stack.append((ni, nj))
                

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == '1' and (i, j) not in seen:
                    res += 1
                    dfs(i, j)

        return res
