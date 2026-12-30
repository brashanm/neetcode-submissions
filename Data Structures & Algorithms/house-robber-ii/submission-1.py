class Solution:
    def rob(self, nums: List[int]) -> int:
        includeFirst = {}
        includeLast = {}
        def dfs(index, lastIndex, dp):
            if index >= lastIndex:
                return 0
            
            if index in dp:
                return dp[index]

            maxAmount = max(nums[index] + dfs(index + 2, lastIndex, dp), dfs(index + 1, lastIndex, dp))

            dp[index] = maxAmount
            return maxAmount
        if len(nums) == 1:
            return nums[0]

        return max(dfs(0, len(nums) - 1, includeFirst), dfs(1, len(nums), includeLast))