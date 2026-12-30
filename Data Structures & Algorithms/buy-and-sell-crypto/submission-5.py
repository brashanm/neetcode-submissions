class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minimum = float('inf')
        profit = 0

        for num in prices:
            minimum = min(minimum, num)
            profit = max(profit, num - minimum)
        
        return profit