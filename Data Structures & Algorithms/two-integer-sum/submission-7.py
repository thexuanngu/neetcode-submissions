class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        leftovers = {}

        for i in range(len(nums)):
            if target - nums[i] in leftovers:
                return[leftovers[target - nums[i]], i]
            else:
                leftovers[nums[i]] = i