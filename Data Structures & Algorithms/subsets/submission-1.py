class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # [1, 2, 3]
        res = []

        def backtrack(index, subset):
            if index == len(nums):
                res.append(subset.copy())
                return
            
            # Case where we don't
            backtrack(index + 1, subset.copy())

            # Case where we take the number
            subset.append(nums[index])
            backtrack(index + 1, subset.copy())

        backtrack(0, [])
        return res