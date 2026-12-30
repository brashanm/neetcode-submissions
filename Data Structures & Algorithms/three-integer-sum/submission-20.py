class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        result = []
        sortedNums = sorted(nums)
        for index, num in enumerate(sortedNums):
            if num > 0:
                break

            if index > 0 and num == sortedNums[index - 1]:
                continue
            
            left = index + 1
            right = len(sortedNums) - 1
            
            while left < right:
                left_number = sortedNums[left]
                right_number = sortedNums[right]
                if num + left_number + right_number == 0:
                    result.append([num, left_number, right_number])
                    left += 1
                    right -= 1
                    while left < right and sortedNums[left] == sortedNums[left - 1]:
                        left += 1
                        continue
                elif num + left_number + right_number > 0:
                    right -= 1
                else:
                    left += 1
        return result