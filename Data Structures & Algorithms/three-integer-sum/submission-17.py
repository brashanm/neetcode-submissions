class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        result = []
        for index, num in enumerate(sorted_nums):
            if num > 0:
                break
            if index > 0 and num == sorted_nums[index - 1]:
                continue   
            left = index + 1
            right = len(nums) - 1
            while left < right:
                threeSum = num + sorted_nums[left] + sorted_nums[right]
                if threeSum < 0:
                    left += 1
                elif threeSum > 0:
                    right -= 1
                else:
                    result.append([num, sorted_nums[left], sorted_nums[right]])
                    left += 1
                    right -= 1
                    while sorted_nums[left] == sorted_nums[left - 1] and left < right:
                        left += 1
        return result
            