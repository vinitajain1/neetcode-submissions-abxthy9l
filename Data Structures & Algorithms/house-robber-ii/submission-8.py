class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        dp = {}
        if len(nums)==1:
            return nums[0]
        def dfs(index,length):
            if index>=length:
                return 0
            if (index,length) in dp:
                return dp[(index,length)]
            dp[(index,length)] = max(nums[index]+dfs(index+2,length),dfs(index+1,length))
            return dp[(index,length)]

        return max(dfs(0,n-1),dfs(1,n))