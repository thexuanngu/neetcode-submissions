class Twitter:
    def __init__(self):
        self.followMap = defaultdict(set)
        self.tweetMap = defaultdict(deque)
        self.count = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetMap[userId].append([self.count, tweetId])
        if len(self.tweetMap[userId]) > 10:
            self.tweetMap[userId].popleft()
        self.count -= 1
        

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []
        self.followMap[userId].add(userId)

        if len(self.followMap[userId]) >= 10:
            maxHeap = []
            for followeeId in self.followMap[userId]:
                if followeeId in self.tweetMap:
                    index = len(self.tweetMap[followeeId]) - 1  # most recent tweet
                    count, tweetId = self.tweetMap[followeeId][index]
                    heapq.heappush(maxHeap, [-count, tweetId, followeeId, index - 1])
                    if len(maxHeap) > 10:  # clean up the users (easy way to remove less recent)
                        heapq.heappop(maxHeap)
            while maxHeap:  # move from the maxheap -> minheap
                count, tweetId, followeeId, index = heapq.heappop(maxHeap)
                heapq.heappush(minHeap, [-count, tweetId, followeeId, index])
                
        else:
            for followeeId in self.followMap[userId]:
                if followeeId in self.tweetMap:
                    index = len(self.tweetMap[followeeId]) - 1
                    count, tweetId = self.tweetMap[followeeId][index]  # no need to filter accounts
                    heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1])

        while minHeap and len(res) < 10:  # core logic
            count, tweetId, followeeId, index = heapq.heappop(minHeap)  # pop most recent
            res.append(tweetId)
            if index >= 0:
                count, tweetId = self.tweetMap[followeeId][index]  # index refers to the next most recent tweet
                # push the next relevant metadata
                heapq.heappush(minHeap, [count, tweetId, followeeId, index - 1])

        return res
    

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followMap[followerId]:    # safety check
            self.followMap[followerId].remove(followeeId)
        
