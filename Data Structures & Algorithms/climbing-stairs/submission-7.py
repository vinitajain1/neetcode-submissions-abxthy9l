class Solution:
    def climbStairs(self, n: int) -> int:
        dp = {}
        def dfs(n):
            if n==1:
                return 1
            if n==2:
                return 2
            if n in dp:
                return dp[n]
            dp[n] = dfs(n-2)+dfs(n-1)
            return dp[n]
        return dfs(n)