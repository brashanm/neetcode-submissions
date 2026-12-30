class Solution:
    def canJump(self, nums):
        def dfs(index):
            if index == len(nums) - 1:
                return True
            
            end = min(len(nums) - 1, index + nums[index])

            for i in range(index + 1, end + 1):
                if dfs(i):
                    return True
            return False

        return dfs(0)