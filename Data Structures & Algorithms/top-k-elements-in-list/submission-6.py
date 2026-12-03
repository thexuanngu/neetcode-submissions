class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        countBuckets = [[] for _ in range((n + 1))]
        
        for num, count in Counter(nums).items():
            countBuckets[count].append(num)

        res = []
        for i in range(n, -1, -1):
            if countBuckets[i]: 
                for e in countBuckets[i]:
                    res.append(e)
                    k -= 1
                    if k == 0:
                        return res
        