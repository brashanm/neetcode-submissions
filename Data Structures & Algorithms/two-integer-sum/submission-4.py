class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        complements = dict()
        for index, num in enumerate(nums):
            difference = target - num
            if difference in complements:
                last_index = complements[difference]
                return [last_index, index]
            else:
                complements[num] = index
        return []