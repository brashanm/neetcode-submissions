class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # [2, 8, 1, 4, 5]

        solution = 0
        max_right = [0] * len(prices)

        current_max = 0
        for i in range(len(max_right) - 1, -1, -1):
            current_max = max(current_max, prices[i])
            max_right[i] = current_max

        for i in range(len(prices)):
            current_price = prices[i]
            difference = max_right[i] - current_price
            solution = max(solution, difference)

        return solution

