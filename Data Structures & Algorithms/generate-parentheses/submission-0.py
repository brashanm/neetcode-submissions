class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        open_count = 0
        close_count = 0
        answer = []

        def dfs(string_so_far, open_count, close_count):
            if len(string_so_far) == 2 * n:
                answer.append(string_so_far)
                return
            
            if close_count < open_count:
                if open_count == n:
                    dfs(string_so_far + ")", open_count, close_count + 1)
                else:
                    dfs(string_so_far + "(", open_count + 1, close_count)
                    dfs(string_so_far + ")", open_count, close_count + 1)
            else:
                dfs(string_so_far + "(", open_count + 1, close_count)
        
        dfs("", 0, 0)
        return answer
                
