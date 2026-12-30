class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def backtrack(subset, leftovers):
            if len(subset) == len(nums):
                res.append(subset.copy())
                return

            for number in leftovers:
                subset.append(number)
                backtrack(subset, filter(lambda x: x not in subset, nums))
                subset.pop()

        backtrack([], nums)
        return res