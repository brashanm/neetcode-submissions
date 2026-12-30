class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []

        candidates.sort()
        # [9,2,2,4,6,1,5]
        # [1,2,2,4,5,6,9]

        def backtrack(subset, index):
            sumSoFar = sum(subset)
            if sumSoFar == target and subset not in result:
                result.append(subset.copy())
                return
            
            if sumSoFar > target or index > len(candidates):
                return
            
            for i in range(index, len(candidates)):
                subset.append(candidates[i])
                backtrack(subset, i + 1)

                subset.pop()
                backtrack(subset, i + 1)

        backtrack([], 0)
        return result