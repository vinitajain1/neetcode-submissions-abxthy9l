class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m,n = len(obstacleGrid),len(obstacleGrid[0])
        directions = [[1,0],[0,1]]
        dp = {}
        def dfs(i,j):
            if i<0 or j<0 or i>=m or j>=n or obstacleGrid[i][j]==1:
                return 0
            if i==m-1 and j==n-1:
                return 1
            if (i,j) in dp:
                return dp[(i,j)]
            path = 0
            for dr,dc in directions:
                row,col = dr+i,dc+j
                path+=dfs(row,col)
            dp[(i,j)] = path
            return path
        return dfs(0,0)