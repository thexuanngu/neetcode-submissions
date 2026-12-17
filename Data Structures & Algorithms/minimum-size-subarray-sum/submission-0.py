class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        minLen = len(nums) + 1

        l = 0

        curSum = 0
        for r in range(len(nums)):
            curSum += nums[r]
            if curSum >= target:
                while curSum - nums[l] >= target:
                    curSum -= nums[l]
                    l += 1
                minLen = min(minLen, r - l + 1)
        return minLen if minLen != len(nums) + 1 else 0

