class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        dp = {}
        def dfs(idx,buy):
            if idx>=len(prices):
                return 0
            if (idx,buy) in dp:
                return dp[(idx,buy)]
            res = 0
            if buy:
                res+=max(dfs(idx+1,0)-prices[idx],dfs(idx+1,1))
            else:
                res+=max(dfs(idx+2,1)+prices[idx],dfs(idx+1,0))
            dp[(idx,buy)] = res
            return res
        return dfs(0,1)