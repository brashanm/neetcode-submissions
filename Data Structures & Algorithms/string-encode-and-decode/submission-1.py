class Solution:
    def encode(self, strs: List[str]) -> str:
        solution = ""
        for word in strs:
            solution += str(len(word)) + "#" + word
        return solution

    def decode(self, s: str) -> List[str]:
        solution = []
        index = 0

        while index < len(s):
            nextIndex = index
            while s[nextIndex] != "#":
                nextIndex += 1
            length = int(s[index:nextIndex])
            index = nextIndex + 1
            nextIndex = index + length
            word = s[index:nextIndex]
            solution.append(word)
            index = nextIndex
        return solution