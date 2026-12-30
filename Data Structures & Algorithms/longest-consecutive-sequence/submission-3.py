class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numSet = set(nums)
        maxCount = 0
        for num in nums:
            current_count = 1
            current = num
            while current + 1 in numSet:
                current_count += 1
                current += 1
            
            maxCount = max(maxCount, current_count)
        return maxCount