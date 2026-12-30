class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        left = 0
        right = (m * n) - 1

        while left <= right:
            middle = left + (right - left) // 2
            middle_row = middle // n
            middle_col = middle % n 
            current_value = matrix[middle_row][middle_col]
            if current_value > target:
               right = middle - 1
            elif current_value < target:
                left = middle + 1
            else:
                return True
        return False

