class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap=[]
        for x,y in points:
            v=-(x*x+y*y)
            #heapq.heapify(heap,)
            if len(heap) < k:
                heapq.heappush(heap, (v, x, y))
            else:
                heapq.heappushpop(heap, (v, x, y))
        return [[x,y] for _,x,y in heap]