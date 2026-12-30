class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Check row
        for row in board:
            rowSet = set()
            for number in row:
                if number == '.':
                    continue
                if number in rowSet:
                    return False
                rowSet.add(number)

        # Check col
        for row in range(len(board)):
            colSet = set()
            for col in range(len(board)):
                current = board[col][row]
                if current == '.':
                    continue
                if current in colSet:
                    return False
                colSet.add(current)

        # Check square
        squareSet = [[set() for i in range(3)] for j in range(3)]
        for row in range(len(board)):
            for col in range(len(board)):
                row_square = row // 3
                col_square = col // 3
                current = board[row][col]
                if current == '.':
                    continue
                if current in squareSet[row_square][col_square]:
                    return False
                squareSet[row_square][col_square].add(current)
        return True





