class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # similar to walls and gates, let's find all the rotten and fresh fruit
        rotten_q, fresh_q = [], set() # use set for fresh_q for O(1) removal and insertion

        # find all rotten and fresh fruits
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    rotten_q.append((i, j))
                elif grid[i][j] == 1:
                    fresh_q.add((i, j))

        # start at minute 0
        minute = 0
        while rotten_q: # while there's rotten fruit to process at current minute
            nextMinuteList = []
            for i, j in rotten_q:
                for ni, nj in [(i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)]:
                    if (ni, nj) in fresh_q: # prev. set removes need for bounds check
                        fresh_q.remove((ni, nj))
                        nextMinuteList.append((ni, nj))
            rotten_q = nextMinuteList # if nextMinuteList empty -> it will stop next iteration
            if nextMinuteList:
                minute += 1 # if there are rotten fruits, we will need another minute
        return minute if not fresh_q else -1

        