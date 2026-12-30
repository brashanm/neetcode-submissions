class Solution:
    def isValid(self, s: str) -> bool:
        brackets = {
            "}" : "{",
            "]" : "[",
            ")" : "("
        }
        stack = []
        for char in s:
            if char in brackets:
                corresponding = brackets[char]
                if len(stack) == 0:
                    return False
                last = stack.pop()
                if corresponding != last:
                    return False
            else:
                stack.append(char)
        return len(stack) == 0