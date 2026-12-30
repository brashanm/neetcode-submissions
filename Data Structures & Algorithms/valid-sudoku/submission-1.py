class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        rows = [set() for i in range(9)]
        cols = [set() for i in range(9)]
        boxes = [[set() for i in range(3)] for j in range(3)]

        for row in range(9):
            for index in range(9):
                current = board[row][index]
                if current in rows[row]:
                    return False
                elif current != ".": 
                    rows[row].add(current)
                
                if current in cols[index]:
                    return False
                elif current != ".":
                    cols[index].add(current)

                grid_row = row // 3
                grid_index = index // 3

                if current in boxes[grid_index][grid_row]:
                    return False
                elif current != ".":
                    boxes[grid_index][grid_row].add(current)
        return True