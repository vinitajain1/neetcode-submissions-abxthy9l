class Solution:
    def stoneGame(self, piles: List[int]) -> bool:
        n = len(piles)-1
        dp = {}
        def dfs(l,r,alice):
            if l>r:
                return 0
            if(l,r,alice) in dp:
                return dp[(l,r,alice)]
            res = 0
            if alice:
                res+=max(piles[l]+dfs(l+1,r,0),piles[r]+dfs(l,r-1,0))
            else:
                res-=min(piles[l]-dfs(l+1,r,1),piles[r]-dfs(l,r-1,1))
            dp[(l,r,alice)] = res
            return dp[(l,r,alice)]
        res = dfs(0,n,1)
        return True if res>=0 else False