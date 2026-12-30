class Solution:
    def isValid(self, array: List[str]) -> bool:
        seen = set()
        for num in array:
            if num == ".":
                continue
            elif num in seen:
                return False
            else:
                seen.add(num)
        return True

    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # check a row
        for row in board:
            if not self.isValid(row):
                return False
        # check a column
        for i in range(9):
            column = [row[i] for row in board]
            if not self.isValid(column):
                return False

        box_dict = {
            (0, 0): 0,
            (0, 1): 1,
            (0, 2): 2,
            (1, 0): 3,
            (1, 1): 4, 
            (1, 2): 5,
            (2, 0): 6,
            (2, 1): 7,
            (2, 2): 8
        }

        box_set = [set() for _ in range(9)]

        for row in range(9):
            for col in range(9):
                box_row = row // 3
                box_col = col // 3
                set_index = box_dict[(box_row, box_col)]
                current = board[row][col]
                if current == ".":
                    continue
                elif current in box_set[set_index]:
                    return False
                else:
                    box_set[set_index].add(current)
        
        return True



        