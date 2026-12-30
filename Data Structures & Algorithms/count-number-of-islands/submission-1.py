class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # Given: A grid with 1s and 0s where 1s is land and can connect with other
        # ones horizontally and vertically (we also know the grid is surround by water)

        # Required: the number of islands

        numOfIslands = 0
        seen = set()

        def dfs(row, col):
            if not (0 <= row < len(grid) and 0 <= col < len(grid[0])):
                return
            
            if (row, col) in seen:
                return
            
            if grid[row][col] == "0":
                return
            
            seen.add((row, col))
            for x, y in [(-1, 0), (0, -1), (1, 0), (0, 1)]:
                dfs(row + x, col + y)

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col] == "1" and (row, col) not in seen:
                    numOfIslands += 1
                    dfs(row, col)
                else:
                    continue
        return numOfIslands