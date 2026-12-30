class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        absolute_max = 0
        for number in nums:
            current_max = 1
            current_number = number
            while current_number + 1 in num_set:
                current_max += 1
                current_number += 1
            absolute_max = max(absolute_max, current_max)
        return absolute_max