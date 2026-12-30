class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [10,1,5,6,7,1]
        answer = 0
        lowest = prices[0] if len(prices) > 0 else 0
        for i in range(len(prices)):
            if prices[i] < lowest:
                lowest = prices[i]
            answer = max(answer, prices[i] - lowest)
        return answer