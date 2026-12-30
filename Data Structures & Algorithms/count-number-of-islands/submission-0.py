class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def dfs(row, col, grid, seen):
            if not (0 <= row < len(grid) and 0 <= col < len(grid[0])):
                return
            if (row, col) in seen:
                return
            if grid[row][col] == "0":
                return

            seen.add((row, col))
            for x, y in [(-1, 0), (0, 1), (1, 0), (0, -1)]:
                dfs(row + x, col + y, grid, seen)

        seen = set()
        numberOfIslands = 0

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1" and (row, col) not in seen:
                    dfs(row, col, grid, seen)
                    numberOfIslands += 1
                else:
                    continue
        return numberOfIslands