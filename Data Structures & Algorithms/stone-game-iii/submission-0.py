class Solution:
    def stoneGameIII(self, stoneValue: List[int]) -> str:
        n = len(stoneValue)
        dp = {}
        def dfs(idx,alice):
            if idx>=n:
                return 0
            if (idx,alice) in dp:
                return dp[(idx,alice)]
            res = float("-inf") if alice==1 else float("inf")
            score = 0
            for i in range(idx,min(idx+3,n)):
                if alice==1:
                    score+=stoneValue[i]
                    res = max(res,score+dfs(i+1,0))
                else:
                    score-=stoneValue[i]
                    res = min(res,score+dfs(i+1,1))
            dp[(idx,alice)] = res
            return res
        result = dfs(0,1)
        if result==0:
            return "Tie"
        return "Alice" if result>0 else "Bob"