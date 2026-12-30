class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        seen = set()
        maxArea = 0

        def dfs(row, col):
            if not (0 <= row < ROWS) or not (0 <= col < COLS):
                return 0

            if (row, col) in seen:
                return 0

            if grid[row][col] == 0:
                return 0

            seen.add((row, col))

            
            return 1 + dfs(row + 1, col) + dfs(row, col + 1) + dfs(row - 1, col) + dfs(row, col - 1)
        

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 1 and (row, col) not in seen:
                    maxArea = max(maxArea, dfs(row, col))

        return maxArea
