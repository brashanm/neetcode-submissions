from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        rotten = collections.deque()
        time = 0
        fresh = 0

        for row in range(ROWS):
            for col in range(COLS):
                if grid[row][col] == 2:
                    rotten.append((row, col))
                elif grid[row][col] == 1:
                    fresh += 1

        directions = [
            (1, 0),
            (0, 1),
            (-1, 0),
            (0, -1)
        ]

        while fresh > 0 and rotten:
            length = len(rotten)
            for i in range(length):
                cur_row, cur_col = rotten.popleft()

                for up, right in directions:
                    new_row = cur_row + up
                    new_col = cur_col + right

                    if (0 <= new_row < ROWS) and (0 <= new_col < COLS) and grid[new_row][new_col] == 1:
                        grid[new_row][new_col] = 2
                        fresh -= 1
                        rotten.append((new_row, new_col))

            time += 1
        
        return time if fresh == 0 else -1




