class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        myDict = dict()

        for index, num in enumerate(nums):
            if num in myDict:
                return [myDict[num], index]
            else:
                myDict[target - num] = index
        return []