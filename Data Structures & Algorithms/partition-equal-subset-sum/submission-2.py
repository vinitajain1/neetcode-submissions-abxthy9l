class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        s = sum(nums)
        if s%2:
            return False
        half = s//2
        dp = {}
        def dfs(idx,half):
            if idx>=len(nums):
                return half==0
            if half<0:
                return False
            if (idx,half) in dp:
                return dp[(idx,half)]
            dp[(idx,half)] = dfs(idx+1,half) or dfs(idx+1,half-nums[idx])
            return dp[(idx,half)]

        return dfs(0,half)