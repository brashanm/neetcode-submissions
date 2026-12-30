class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        longest = 0
        num_set = set(nums)

        for number in nums:
            if (number - 1) not in num_set:
                length = 1
                while (number + length) in num_set:
                    length += 1
                longest = max(longest, length)
        return longest