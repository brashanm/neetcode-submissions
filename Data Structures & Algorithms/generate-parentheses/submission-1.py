class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []
        openCount = 0
        closeCount = 0

        def backtrack(openCount, closeCount, stringSoFar):
            if openCount == n and closeCount == n:
                result.append(stringSoFar)
                return

            if closeCount < openCount:
                if openCount == n:
                    backtrack(openCount, closeCount + 1, stringSoFar + ")")
                else:
                    backtrack(openCount + 1, closeCount, stringSoFar + "(")
                    backtrack(openCount, closeCount + 1, stringSoFar + ")")
            else:
                backtrack(openCount + 1, closeCount, stringSoFar + "(")
            
        backtrack(0, 0, "")
        return result