class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # left = 0
        # right = len(nums) - 1
        # while left <= right:
        #     middle = left + ((right - left) // 2)

        #     if nums[middle] > target:
        #         right = middle - 1
        #     elif nums[middle] < target:
        #         left = middle + 1
        #     else:
        #         return middle
        # return -1
        return self.binary_search(0, len(nums) - 1, nums, target)
    
    def binary_search(self, left, right, nums, target):
        if left > right:
            return -1

        middle = left + ((right - left) // 2)

        if nums[middle] > target:
            return self.binary_search(left, middle - 1, nums, target)
        elif nums[middle] < target:
            return self.binary_search(middle + 1, right, nums, target)
        else:
            return middle
        
