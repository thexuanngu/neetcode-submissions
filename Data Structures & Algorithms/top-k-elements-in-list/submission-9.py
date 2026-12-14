class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        buckets = [[] for _ in range(n + 1)] 

        for number, count in Counter(nums).items():
            buckets[count].append(number)
        res = []

        for i in range(n, -1, -1):
            if not buckets[i]: continue
            for num in buckets[i]:
                res.append(num)
                k -= 1
                if k <= 0: return res


