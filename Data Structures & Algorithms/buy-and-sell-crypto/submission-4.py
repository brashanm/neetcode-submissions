class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [10,1,5,6,7,1]
        answer = 0
        lowest = prices[0] if len(prices) > 0 else 0
        for num in prices:
            if num < lowest:
                lowest = num
            answer = max(answer, num - lowest)
        return answer