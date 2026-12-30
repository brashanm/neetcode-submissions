class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS, COLS = len(grid), len(grid[0])

        directions = [
            (1, 0),
            (0, 1),
            (-1, 0),
            (0, -1)
        ]

        chests = collections.deque()
        land = 0

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 0:
                    chests.append((row, col))

        while chests:
            cur_row, cur_col = chests.popleft()
            current = grid[cur_row][cur_col]
            for up, right in directions:
                new_row, new_col = cur_row + up, cur_col + right

                if not (0 <= new_row < ROWS) or not (0 <= new_col < COLS):
                    continue
                
                if grid[new_row][new_col] == -1 or grid[new_row][new_col] == 0:
                    continue

                if current + 1 < grid[new_row][new_col]:
                    grid[new_row][new_col] = current + 1
                    chests.append((new_row, new_col))
        

        




            