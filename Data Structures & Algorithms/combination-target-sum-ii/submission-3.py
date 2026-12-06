class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        res = []
        seen = set()

        # choices, constraints, base cases, backtrack
        def backtrack(i, path, curSum):
            # base case 1: curSum matches target
            if curSum == target:
                if tuple(path) not in seen:
                    seen.add(tuple(path))
                    res.append(path[:])
                return

            # base case 2: invalid combination:
            if curSum > target or i >= len(candidates):
                return

            # actual backtracking logic -> we can either choose to use or skip the number at the index we are at
            if curSum + candidates[i] <= target:
                path.append(candidates[i])
                backtrack(i + 1, path, curSum + candidates[i])
                path.pop()
            
            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1
            backtrack(i + 1, path, curSum)

            return res
        
        # actual functionoutput
        return backtrack(0, [], 0)