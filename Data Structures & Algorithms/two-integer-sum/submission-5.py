class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # example: [3,4,5,6]
        # [3: 0] -> [3: 0]
        myDict = dict()
        for index, num in enumerate(nums):
            n = target - num
            if n in myDict:
                return [myDict[n], index]
            else:
                myDict[num] = index
        return []