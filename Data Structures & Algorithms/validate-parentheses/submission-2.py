class Solution:
    def isValid(self, s: str) -> bool:
        parentheses = {
            "}" : "{",
            "]" : "[",
            ")" : "(",
        }
        myStack = []
        for char in s:
            if char in parentheses:
                if len(myStack) == 0:
                    return False
                lastElement = myStack.pop()
                if lastElement == parentheses[char]:
                    continue
                else:
                    return False
            else:
                myStack.append(char)
        if len(myStack) == 0:
            return True
        else:
            return False