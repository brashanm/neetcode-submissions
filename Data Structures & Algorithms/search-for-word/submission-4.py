class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS = len(board)
        COLUMNS = len(board[0])

        seen = []

        def dfs(r, c, stringSoFar):
            if r < 0 or c < 0 or r >= ROWS or c >= COLUMNS or (r, c) in seen:
                return False
            
            if len(stringSoFar) > len(word):
                return False

            letter = board[r][c]

            if word[len(stringSoFar)] != letter:
                return False
            
            stringSoFar += letter
            seen.append((r, c))

            if stringSoFar == word:
                return True

            capture = dfs(r + 1, c, stringSoFar) or dfs(r, c + 1, stringSoFar) or dfs(r - 1, c, stringSoFar) or dfs(r, c - 1, stringSoFar)

            seen.pop()

            return capture


        for row in range(ROWS):
            for col in range(COLUMNS):
                if board[row][col] == word[0]:
                    if dfs(row, col, f""):
                        return True

        return False