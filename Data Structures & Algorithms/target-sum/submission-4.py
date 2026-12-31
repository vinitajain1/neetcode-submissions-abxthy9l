class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        dp = {}
        def dfs(idx,tar):
            if idx>=len(nums):
                return 1 if tar==0 else 0
            if (idx,tar) in dp:
                return dp[(idx,tar)]
            dp[(idx,tar)] = dfs(idx+1,tar-nums[idx])+dfs(idx+1,tar+nums[idx])
            return dp[(idx,tar)]

        return dfs(0,target)