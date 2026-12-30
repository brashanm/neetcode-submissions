class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        for i in range(9):
            rows = set()
            for j in range(9):
                current = board[i][j]
                if current in rows:
                    return False
                elif current != '.':
                    rows.add(current)
        
        for i in range(9):
            cols = set()
            for j in range(9):
                current = board[j][i]
                if current in cols:
                    return False
                elif current != '.':
                    cols.add(current)

        starts = [
            (0, 0), (0, 3), (0, 6), 
            (3, 0), (3, 3), (3, 6), 
            (6, 0), (6, 3), (6, 6)
        ]

        for i, j in starts:
            s = set()
            for row in range(i, i + 3):
                for col in range(j, j + 3):
                    current = board[row][col]
                    if current in s:
                        return False
                    elif current != '.':
                        s.add(current)

        return True
