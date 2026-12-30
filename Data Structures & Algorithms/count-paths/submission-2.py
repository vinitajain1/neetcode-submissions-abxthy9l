class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        
        directions = [[0,1],[1,0]]
        dp = {}
        def dfs(i,j):
            if i==m-1 and j==n-1:
                return 1
            if i<0 or j<0 or i>=m or j>=n:
                return 0
            if (i,j) in dp:
                return dp[(i,j)]
            res = 0
            for dr,dc in directions:
                res+=dfs(dr+i,dc+j)
            dp[(i,j)] = res
            return res
        return dfs(0,0)