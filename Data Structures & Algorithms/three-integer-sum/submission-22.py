class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        length = len(nums)
        nums.sort()
        solution = []
        for index, current in enumerate(nums):
            if current > 0:
                break

            if index > 0 and current == nums[index - 1]:
                continue

            left = index + 1
            right = length - 1
            while left < right:
                if nums[left] + nums[right] + current == 0:
                    solution.append([current, nums[left], nums[right]])
                    left += 1
                    right -= 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                elif nums[left] + nums[right] + current > 0 :
                    right -= 1
                else:
                    left += 1

        return solution