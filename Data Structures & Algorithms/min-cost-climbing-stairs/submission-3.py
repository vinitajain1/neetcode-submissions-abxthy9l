class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        
        dp = {}
        def dfs(index):
            if index>len(cost)-1:
                return 0
            if index in dp:
                return dp[index]
            dp[index] = cost[index] + min(dfs(index+1),dfs(index+2))
            return dp[index]

        return min(dfs(0),dfs(1))