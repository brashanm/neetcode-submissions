class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        solution = 0
        seen = set()
        set_nums = set(nums)
        for num in nums:
            if num in seen:
                continue
            current = 1
            while num + 1 in set_nums:
                seen.add(num)
                current += 1
                num += 1
            solution = max(current, solution)
        
        return solution
        
