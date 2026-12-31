class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        dp = {}
        m,n = len(s),len(t)
        def dfs(i,j):
            if j>=n:
                return 1
            if i>=m:
                return 0
            if (i,j) in dp:
                return dp[(i,j)]
            sub = dfs(i+1,j)
            if s[i]==t[j]:
                sub+=dfs(i+1,j+1)
            dp[(i,j)] = sub
            return sub
        return dfs(0,0)