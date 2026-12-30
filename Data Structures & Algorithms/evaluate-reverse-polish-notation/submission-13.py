class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        # input: ["1", "2", "+", "3", "*", "4", "-"]
        # = ["3", "3", "*", "4", "-"]
        # = ["9", "4", "-"]
        # = ["5"]

        stack = []

        for char in tokens:
            if char == "+":
                second_value, first_value = stack.pop(), stack.pop()
                stack.append(first_value + second_value)
            elif char == "-":
                second_value, first_value = stack.pop(), stack.pop()
                stack.append(first_value - second_value)
            elif char == "*":
                second_value, first_value = stack.pop(), stack.pop()
                stack.append(first_value * second_value)
            elif char == "/":
                second_value, first_value = stack.pop(), stack.pop()
                stack.append(math.trunc(first_value / second_value))
            else:
                stack.append(int(char))

        return stack[0] if stack else 0

