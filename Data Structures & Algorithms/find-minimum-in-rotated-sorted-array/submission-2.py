class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Input: nums = [3,4,5,6,1,2]
        left = 0
        right = len(nums) - 1
        while left < right:
            middle = left + (right - left) // 2
            if nums[middle] > nums[right]:
                left = middle + 1
            else:
                right = middle
        return nums[left]