class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        parentheses = {
            '}': '{',
            ']': '[',
            ')': '('
        }

        # input: s = "([{}])"

        for char in s:
            if char in parentheses:
                if not stack:
                    return False
                last = stack.pop()
                if last != parentheses[char]:
                    return False
            else:
                stack.append(char)
        return not stack
