class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.data = nums
        self.k = k
        heapq.heapify_max(nums)

    def add(self, val: int) -> int:
        heapq.heappush_max(self.data, val)
        return heapq.nlargest(self.k, self.data)[-1]
        
