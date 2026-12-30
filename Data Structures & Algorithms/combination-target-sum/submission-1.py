class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        # input: [2, 5, 6, 9]

        def backtrack(subset):
            if sum(subset) > target:
                return
        
            if sum(subset) == target:
                res.append(subset.copy())
                return
                
            for num in nums:
                if subset and subset[-1] > num:
                    continue
                subset.append(num)
                backtrack(subset.copy())
                subset.pop()
        
        backtrack([])

        return res

            


            


            