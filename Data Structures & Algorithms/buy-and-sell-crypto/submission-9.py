class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        right = 1
        solution = 0
        while right < len(prices):
            if prices[left] < prices[right]:
                solution = max(solution, prices[right] - prices[left])
                right += 1
            else:
                left += 1
                right = left + 1

        return solution
