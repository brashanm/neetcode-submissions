class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        for index, indexNum in enumerate(nums):
            if index > 0 and indexNum == nums[index - 1]:
                continue
            
            lower = index + 1
            higher = len(nums) - 1
            while lower < higher:
                if (indexNum + nums[lower] + nums[higher] > 0):
                    higher -= 1
                elif (indexNum + nums[lower] + nums[higher] < 0):
                    lower += 1
                else:
                    res.append([indexNum, nums[lower], nums[higher]])
                    lower += 1
                    while nums[lower] == nums[lower - 1] and lower < higher:
                        lower += 1
        return res
            



