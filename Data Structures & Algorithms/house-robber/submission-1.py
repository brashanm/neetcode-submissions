class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = {}

        def dfs(index):
            if index >= len(nums):
                return 0

            if index in dp:
                return dp[index]

            maxAmount = max(nums[index] + dfs(index + 2), dfs(index + 1))

            dp[index] = maxAmount

            return maxAmount

        return dfs(0)