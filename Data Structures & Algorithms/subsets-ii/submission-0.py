class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        result = []

        nums.sort()


        # [1, 1, 2]
        def backtrack(subset, index):
            if subset in result:
                return

            if index >= len(nums):
                result.append(subset.copy())
                return
            
            subset.append(nums[index])
            backtrack(subset, index + 1)

            subset.pop()
            backtrack(subset, index + 1)

        
        backtrack([], 0)

        return result
