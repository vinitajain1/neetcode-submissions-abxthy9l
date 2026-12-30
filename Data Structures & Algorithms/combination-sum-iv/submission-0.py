class Solution:
    def combinationSum4(self, nums: List[int], target: int) -> int:
        nums.sort()
        dp = {}
        def dfs(target):
            if target<0:
                return 0
            if target==0:
                return 1
            if target in dp:
                return dp[target]
            res = 0
            for i in range(len(nums)):
                res+=dfs(target-nums[i])
            dp[target] = res
            return res
        return dfs(target)