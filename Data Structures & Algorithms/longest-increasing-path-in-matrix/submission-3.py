class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        rows,cols = len(matrix),len(matrix[0])
        directions = [[0,1],[1,0],[0,-1],[-1,0]]
        visited = set()
        dp = {}
        def dfs(i,j,prev):
            if i<0 or j<0 or i>=rows or j>=cols or matrix[i][j]<=prev:
                return 0
            if (i,j,prev) in dp:
                return dp[(i,j,prev)]
            res = 0
            for dr,dc in directions:
                row,col = dr+i,dc+j
                res = max(res,1+dfs(row,col,matrix[i][j]))
            dp[(i,j,prev)] = res
            return res
        for i in range(rows):
            for j in range(cols):
                dfs(i,j,-1) 
        return max(dp.values())