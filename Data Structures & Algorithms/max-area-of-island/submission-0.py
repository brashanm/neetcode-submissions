class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        max_so_far = 0

        ROWS, COLS = len(grid), len(grid[0])

        seen = set()

        def dfs(row, col):
            if (row < 0 or col < 0 or row >= ROWS or col >= COLS or grid[row][col] == 0 or (row, col) in seen):
                return 0

            seen.add((row, col))

            return 1 + dfs(row + 1, col) + dfs(row - 1, col) + dfs(row, col + 1) + dfs(row, col - 1)
            
        
        for r in range(ROWS):
            for c in range(COLS):
                area = dfs(r, c)
                max_so_far = max(max_so_far, area)
        return max_so_far

        