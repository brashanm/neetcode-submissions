class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        longest = 0
        for num in nums:
            curLongest = 1
            curNum = num
            while curNum + 1 in numSet:
                curLongest += 1
                curNum += 1
            longest = max(longest, curLongest)
        return longest
