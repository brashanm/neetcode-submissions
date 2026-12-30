class Solution:
    def climbStairs(self, n: int) -> int:
        # Given: the number of stairs to reach the top
        # Required: the number of distinct ways we can get to the top

        def dfs(leftover):
            if leftover == 0:
                return 1
            elif leftover == 1:
                return 1
            else:
                return dfs(leftover - 1) + dfs(leftover - 2)
        
        return dfs(n)

        