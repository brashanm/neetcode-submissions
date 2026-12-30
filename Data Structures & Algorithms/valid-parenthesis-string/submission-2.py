class Solution:
    def checkValidString(self, s: str) -> bool:
        left = []
        stars = []

        for index, bracket in enumerate(s):
            if bracket == "(":
                left.append(index)
            elif bracket == "*":
                stars.append(index)
            else:
                if not left and not stars:
                    return False
                if left:
                    left.pop()
                else:
                    stars.pop()
        
        while left and stars:
            if left.pop() > stars.pop():
                return False
        return not left