class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        lis = [1]*len(nums)
        res = lis[0]
        for i in range(1,len(nums)):
            for j in range(0,i):
                if nums[j]<nums[i]:
                    lis[i] = max(lis[i],lis[j]+1)
                    res = max(res,lis[i])
        return res