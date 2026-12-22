class Twitter:

    def __init__(self):
        self.count=0
        self.tweetmap=defaultdict(list) #2 parameters count ,tweetid
        self.followmap=defaultdict(set) # set of followers

    def postTweet(self, userId: int, tweetId: int) -> None:
        
        self.tweetmap[userId].append([self.count,tweetId])
        self.count-=1

    def getNewsFeed(self, userId: int) -> List[int]:
        res=[]
        heap=[]
        self.followmap[userId].add(userId)
        for followeeId in self.followmap[userId]:
            if followeeId in self.tweetmap:
                index=len(self.tweetmap[followeeId])-1
                count,tweetid=self.tweetmap[followeeId][index]
                heap.append([count,tweetid,followeeId,index-1])
        heapq.heapify(heap)
        while heap and len(res)<10:
            count,tweetid,followeeId,index=heapq.heappop(heap)
            res.append(tweetid)
            if index>=0:
                count,tweetid=self.tweetmap[followeeId][index]
                heapq.heappush(heap,[count,tweetid,followeeId,index-1])
        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.followmap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.followmap[followerId]:
            self.followmap[followerId].remove(followeeId)
