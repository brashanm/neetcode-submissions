class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # sorted_nums = sorted(nums)
        # result = []
        # for index, num in enumerate(sorted_nums):
        #     if num > 0:
        #         break
        #     if index > 0 and num == sorted_nums[index - 1]:
        #         continue   
        #     left = index + 1
        #     right = len(nums) - 1
        #     while left < right:
        #         threeSum = num + sorted_nums[left] + sorted_nums[right]
        #         if threeSum < 0:
        #             left += 1
        #         elif threeSum > 0:
        #             right -= 1
        #         else:
        #             result.append([num, sorted_nums[left], sorted_nums[right]])
        #             left += 1
        #             right -= 1
        #             while nums[left] == nums[left - 1] and left < right:
        #                 left += 1
        # return result

        res = []
        nums.sort()

        for i, a in enumerate(nums):
            if a > 0:
                break

            if i > 0 and a == nums[i - 1]:
                continue

            l, r = i + 1, len(nums) - 1
            while l < r:
                threeSum = a + nums[l] + nums[r]
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    r -= 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
                        
        return res
            