class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        r=[]
        if not intervals:
            return [newInterval]
        '''s=intervals[0][0]
        e=intervals[0][1]
        ns=newInterval[0]
        ne=newInterval[1]
        b=False
        intervals = intervals + [[float("inf"), float("inf")]]
        for i in range(1,len(intervals)):
            cs=intervals[i][0]
            ce=intervals[i][1]

            if not b and  ns<s:
                s=ns
                if (cs>ne):
                    e=ne
                else:
                    e=max(e,ne)
                b=True
            if s<=cs<=e:
                e=max(e,ce)
            if s<=ns<=e:
                e=max(e,ne)
                b=True
            
            if(cs>e):
                r.append([s,e])
                s=cs
                e=ce
        if not (b):
            r.append([ns,ne])
        return r'''
        for i in range(len(intervals)):
            if newInterval[1]<intervals[i][0]:
                r.append(newInterval)
                return r+intervals[i:]
            elif newInterval[0]>intervals[i][1]:
                r.append(intervals[i])
            else:
                newInterval=[min(newInterval[0],intervals[i][0]),max(newInterval[1],intervals[i][1])]
        r.append(newInterval)
        return r


