class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        m,n = len(grid),len(grid[0])
        directions = [[0,1],[1,0]]
        dp = {}
        def dfs(i,j):
            if i==m-1 and j==n-1:
                return 0
            if (i,j) in dp:
                return dp[(i,j)]
            s = float("inf")
            for dr,dc in directions:
                row,col = dr+i,dc+j
                if row<0 or col<0 or row>=m or col>=n:
                    continue
                s = min(s,grid[row][col]+dfs(row,col))
            dp[(i,j)] = s
            return s
        return grid[0][0]+dfs(0,0)