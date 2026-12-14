class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # feels like I'm supposed to do dfs, where the left checks pacific and right checks atlantic

        res = []
        pacific, atlantic = {(0, i) for i in range(len(heights[0]))}, {(len(heights) - 1, i) for i in range(len(heights[0]))}

        pacific.update({(j, 0) for j in range(len(heights))})
        atlantic.update({(j, len(heights[0]) - 1) for j in range(len(heights))})

        def dfs(visited):
            q = [(i, j) for i, j in visited]

            while q:
                i, j = q.pop()
                for ni, nj in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
                    if 0 <= ni < len(heights) and 0 <= nj < len(heights[0]):
                        if heights[ni][nj] >= heights[i][j]:
                            if (ni, nj) not in visited:
                                q.append((ni, nj))
                                visited.add((ni, nj))
        dfs(pacific)
        dfs(atlantic)
        return [[i, j] for (i, j) in pacific & atlantic]
