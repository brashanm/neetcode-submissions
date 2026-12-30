class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        sortedNums = sorted(nums)
        result = []
        for index, number in enumerate(sortedNums):
            if number > 0:
                break
            if index > 0 and number == sortedNums[index - 1]:
                continue
            left = index + 1
            right = len(sortedNums) - 1
            while left < right:
                currentSum = number + sortedNums[left] + sortedNums[right]
                if currentSum == 0:
                    result.append([number, sortedNums[left], sortedNums[right]])
                    left += 1
                    right -= 1
                    while sortedNums[left] == sortedNums[left - 1] and left < right:
                        left += 1
                elif currentSum < 0:
                    left += 1
                else:
                    right -= 1
        return result