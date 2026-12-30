class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        answer = 0
        lowest = prices[0]
        for i in range(len(prices)):
            if prices[i] < lowest:
                lowest = prices[i]
            answer = max(answer, prices[i] - lowest)
        return answer