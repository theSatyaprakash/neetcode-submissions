"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        if not intervals:
            return 0
        start=sorted(i.start for i in intervals)
        end=sorted(i.end for i in intervals)

        r=0
        m=0
        sp=0
        ep=0

        while sp<len(start):
            if start[sp]<end[ep]:
                r+=1
                m=max(r,m)
                sp+=1
            else:
                r-=1
                ep+=1
        return m
