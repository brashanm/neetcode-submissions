class Solution:
    def encode(self, strs: List[str]) -> str:
        # ["Hello", "World"] -> "#5Hello#5World"
        solution = ""
        for s in strs:
            solution += str(len(s)) + "#" + s
        return solution
    def decode(self, s: str) -> List[str]:
        # "#5Hello#5World" -> ["Hello", "World"]
        solution = []
        current = 0
        while current < len(s):
            after = current
            while s[after] != '#':
                after += 1

            length = int(s[current: after])
            current = after
            current += 1
            after = current + length
            solution.append(s[current: after])
            current = after
        return solution
