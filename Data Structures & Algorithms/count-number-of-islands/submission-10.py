class Solution:
    def numIslands(self, grid):
        if not grid or not grid[0]:
            return 0
        r=len(grid)
        c=len(grid[0])
        count=0
        def dfs(i,j):
            if i<0 or i>=r or j<0 or j>=c:
                return  
            if (grid[i][j]=='0'):
                return 
            else:
                grid[i][j]='0'
            dfs(i+1,j)
            dfs(i-1,j)
            dfs(i,j+1)
            dfs(i,j-1)


        for i in range (r):
            for j in range(c):
                if grid[i][j]=='1':
                    count+=1
                    dfs(i,j)
        return count