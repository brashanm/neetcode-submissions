class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        currentMax = nums[0]

        for left in range(len(nums)):
            right = left + 1
            while right <= len(nums):
                currentWindow = nums[left: right + 1]
                currentMax = max(currentMax, sum(currentWindow))
                right += 1
        return currentMax
        


