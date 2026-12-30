class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        
        dp = {}
        def dfs(amt):
            if amt in dp:
                return dp[amt]
            if amt==0:
                return 0
            res = float('inf')
            for coin in coins:
                if amt-coin>=0:
                    res = min(res,1+dfs(amt-coin))
            dp[amt]=res
            return res
        minCoins = dfs(amount)
        return -1 if minCoins==float('inf') else minCoins