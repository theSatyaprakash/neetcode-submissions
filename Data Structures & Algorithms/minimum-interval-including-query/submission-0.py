class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        intervals.sort(key=lambda x :x[0])
        sortq=sorted((q,idx) for idx,q in enumerate(queries))
        r=[-1]*len(queries)
        i=0
        n=len(intervals)
        heap=[]

        for q,idx in sortq:
            while i<n and intervals[i][0]<=q:
                left,right=intervals[i]
                heapq.heappush(heap,(right-left+1,right))
                i+=1
            while heap and heap[0][1]<q:
                heapq.heappop(heap)
            if heap:
                r[idx]=heap[0][0]
        return r
