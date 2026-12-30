class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complements = {}
        for i, num in enumerate(nums):
            remainder = target - num
            if remainder in complements:
                index = complements[remainder]
                return [index, i]
            else:
                complements[num] = i
        return []