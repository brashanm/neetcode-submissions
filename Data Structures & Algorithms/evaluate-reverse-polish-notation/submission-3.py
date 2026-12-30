class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def calculate(num1, num2, operation) -> int:
            if operation == "+":
                return num1 + num2
            elif operation == "-":
                return num1 - num2
            elif operation == "*":
                return num1 * num2
            else:  # Division
                return math.trunc(num1 / num2)  # Correct flooring behavior

        stack = []
        for tok in tokens:
            if tok.lstrip("-").isdigit():  # Correct check for numbers (including negatives)
                stack.append(int(tok))
            else:
                num2 = stack.pop()
                num1 = stack.pop()
                result = calculate(num1, num2, tok)
                stack.append(result)

        return stack[0]
            