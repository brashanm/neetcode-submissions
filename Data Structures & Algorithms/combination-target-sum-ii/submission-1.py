class Solution:

    def combinationSum2(self, candidates: List[int] = [], target: int = 0) -> List[List[int]]:
        res = []

        # [9,2,2,4,6,1,5]

        candidates.sort()

        # [1,2,2,4,5,6,9]

        def backtrack(index, subset):
            if sum(subset) > target:
                return
            
            if sum(subset) == target:
                if subset in res:
                    return
                res.append(subset.copy())
                return
            
            for i in range(index, len(candidates)):
                if subset and subset[-1] > candidates[i]:
                    continue
                subset.append(candidates[i])
                backtrack(i + 1, subset)
                subset.pop()


        backtrack(0, [])
        return res
            
