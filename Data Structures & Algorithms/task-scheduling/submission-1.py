class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # returns the minimum number of cpu cycles -> heap + greedy?
        maxHeap, taskCount = [], Counter(tasks)

        if n == 0: # i.e., we don't need a queue
            return taskCount.total()

        for task, count in taskCount.items():
            heapq.heappush_max(maxHeap, (count, task))
        
        # we need to maintain a queue
        queue = deque([])
        res = 0

        while maxHeap or queue: # while there is something to iterate through or consider
            # order: process task -> add to back of queue, append front of queue if needed
            res += 1
            if maxHeap: # maxHeap exists -> pop it
                count, task = heapq.heappop_max(maxHeap)
                count -= 1
                if count != 0: # append to the queue
                    queue.append((res + n, count, task))
            
            # check if we can popleft() from the queue
            if queue:
                if queue[0][0] == res:
                    _, count, task = queue.popleft()
                    heapq.heappush_max(maxHeap, (count, task))
        return res
