class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        minVal = prices[0]
        for price in prices[1:]:
            profit=max(profit,price-minVal)
            minVal = min(minVal,price)
        return profit