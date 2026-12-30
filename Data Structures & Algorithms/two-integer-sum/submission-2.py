class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sums = dict()
        for index, number in enumerate(nums):
            complement = target - number
            if complement in sums:
                return [sums[complement], index]
            else:
                sums[number] = index