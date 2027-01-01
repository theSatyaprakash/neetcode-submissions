class Solution:
    def minCostConnectPoints(self, points: list[list[int]]) -> int:
        n=len(points)
        cost=0
        visit=[False]*n
        mdis=[float("inf")]*n
        mdis[0]=0

        for k in range(n):
            u=-1
            for i in range(n):
                if not visit[i] and (u==-1 or mdis[i]<mdis[u]):
                    u=i
            visit[u]=True
            cost+=mdis[u]
        
            x1,y1=points[u]
            for v in range(n):
                if not visit[v]:
                    dist=abs(x1-points[v][0])+ abs(y1-points[v][1])
                    if dist<mdis[v]:
                        mdis[v]=dist
        return cost


