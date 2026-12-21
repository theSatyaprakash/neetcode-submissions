class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        
        count=Counter(tasks)
        heap=[-i for i in count.values()]
        heapq.heapify(heap)
        q=deque()
        time=0
        while heap or q:
            time+=1
            if heap:
                c=1+heapq.heappop(heap)
                if c<0:
                    q.append([c,time+n])
            if q and q[0][1]==time:
                p=q.popleft()[0]
                heapq.heappush(heap,p)
        return time