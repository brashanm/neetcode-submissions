class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        count = 0

        directions = [
            (1, 0),
            (0, 1),
            (-1, 0),
            (0, -1)
        ]

        HEIGHT = len(grid)
        WIDTH = len(grid[0])

        seen = set()

        def dfs(x, y):
            if not (0 <= x < WIDTH) or not (0 <= y < HEIGHT) or (x, y) in seen:
                return

            if grid[y][x] == "0":
                return
            
            seen.add((x, y))
            
            for up, right in directions:
                dfs(x + right, y + up)

        for y in range(HEIGHT):
            for x in range(WIDTH):
                if grid[y][x] == "1" and (x, y) not in seen:
                    count += 1
                    dfs(x, y)

        return count
            