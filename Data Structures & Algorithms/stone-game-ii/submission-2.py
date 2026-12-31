class Solution:
    def stoneGameII(self, piles: List[int]) -> int:
        dp = {}
        def dfs(idx,M,alice):
            if idx>=len(piles):
                return 0
            if (idx,M,alice) in dp:
                return dp[(idx,M,alice)]
            res = 0 if alice else float('inf')
            total = 0
            for X in range(1,min(2*M,len(piles)-idx)+1):
                if idx+X>len(piles):
                    break
                total+=piles[idx+X-1]
                if alice:
                    res=max(res,total+dfs(idx+X,max(M,X),not alice))
                else:
                    res=min(res,dfs(idx+X,max(M,X),not alice))
            dp[(idx,M,alice)] = res
            return res
        return dfs(0,1,1)