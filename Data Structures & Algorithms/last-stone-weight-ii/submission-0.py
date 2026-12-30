class Solution:
    def lastStoneWeightII(self, stones: List[int]) -> int:
        
        s = sum(stones)
        total = math.ceil(s/2)
        dp = {}
        def dfs(i,tot):
            if i>=len(stones) or tot>=total:
                return abs(tot-(s-tot))
            if (i,tot) in dp:
                return dp[(i,tot)]
            dp[(i,tot)] = min(dfs(i+1,tot),dfs(i+1,tot+stones[i]))
            return dp[(i,tot)]
        return dfs(0,0)