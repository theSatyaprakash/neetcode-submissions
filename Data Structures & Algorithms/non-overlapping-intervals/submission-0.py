class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        r=0
        prevend=intervals[0][1]
        for start,end in intervals[1:]:
            if start>=prevend:
                prevend=end
            else:
                r+=1
                prevend=min(end,prevend)
        return r
                