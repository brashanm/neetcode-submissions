class Solution:
    def encode(self, strs: List[str]) -> str:
        result = ""
        for word in strs:
            result += str(len(word)) + "#" + word
        return result

    def decode(self, s: str) -> List[str]:
        # "4#neet4#love3#you"
        result = []
        index = 0
        while index < len(s):
            next_index = index
            while s[next_index] != "#":
                next_index += 1
            length = int(s[index: next_index])
            index = next_index
            word = s[index + 1: index + 1 + length]
            result.append(word)
            index = index + 1 + length
        return result

