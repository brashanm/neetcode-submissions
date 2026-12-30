class Solution:
    def solve(self, board: List[List[str]]) -> None:
        ROWS, COLS = len(board), len(board[0])

        directions = [
            (1, 0),
            (0, 1),
            (-1, 0),
            (0, -1)
        ]

        def capture(row, col):
            if not (0 <= row < ROWS) or not (0 <= col < COLS):
                return
            
            if board[row][col] != "O":
                return 
                
            board[row][col] = "T"

            for down, right in directions:
                capture(row + down, col + right)
        
        for row in range(ROWS):
            capture(row, 0)
            capture(row, COLS - 1)
        
        for col in range(COLS):
            capture(0, col)
            capture(ROWS - 1, col)
        
        for row in range(ROWS):
            for col in range(COLS):
                if board[row][col] == "O":
                    board[row][col] = "X"
                elif board[row][col] == "T":
                    board[row][col] = "O"

