class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        ROWS, COLS = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()

        def dfs(row, col, visited, previousHeight):
            if not (0 <= row < ROWS) or not (0 <= col < COLS) or (row, col) in visited:
                return

            current = heights[row][col]
            if current < previousHeight:
                return

            visited.add((row, col))

            dfs(row + 1, col, visited, current)
            dfs(row - 1, col, visited, current)
            dfs(row, col + 1, visited, current)
            dfs(row, col - 1, visited, current)

        for col in range(COLS):
            dfs(0, col, pacific, heights[0][col])
            dfs(ROWS - 1, col, atlantic, heights[ROWS - 1][col])

        for row in range(ROWS):
            dfs(row, 0, pacific, heights[row][0])
            dfs(row, COLS - 1, atlantic, heights[row][COLS - 1])

        result = []

        for row in range(ROWS):
            for col in range(COLS):
                if (row, col) in pacific and (row, col) in atlantic:
                    result.append([row, col])

        return result