class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        globalMax,globalMin = nums[0],nums[0]
        currMin,currMax = 0,0
        totol = 0
        for num in nums:
            totol+=num
            currMax=max(currMax+num,num)
            globalMax = max(globalMax,currMax)
            currMin = min(currMin+num,num)
            globalMin=min(globalMin,currMin)
        return max(globalMax,totol-globalMin) if globalMax>0 else globalMax