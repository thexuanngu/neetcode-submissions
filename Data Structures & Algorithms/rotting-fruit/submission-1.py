class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # similar to walls and gates, let's find all the rotten and fresh fruit
        rotten_q, fresh_q = [], set() # data structure can change if needed

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    rotten_q.append((i, j))
                elif grid[i][j] == 1:
                    fresh_q.add((i, j))

        # challenge: implement the logic of fruit rotting here
        minute = 0
        while rotten_q:
            nextMinuteList = []
            for i, j in rotten_q:
                print(minute, (i, j))
                for ni, nj in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
                    if (ni, nj) in fresh_q:
                        fresh_q.remove((ni, nj))
                        nextMinuteList.append((ni, nj))
            rotten_q = nextMinuteList
            if nextMinuteList:
                minute += 1
        return minute if not fresh_q else -1

        