class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxValue = 0
        lowest = prices[0]
        for i in range(len(prices)):
            if lowest > prices[i]:
                lowest = prices[i]
            maxValue = max(maxValue, prices[i] - lowest)
        return maxValue