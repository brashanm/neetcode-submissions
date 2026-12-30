class Solution:
    def encode(self, strs: List[str]) -> str:
        res = ""
        for word in strs:
            res += str(len(word)) + "#" + word
        return res

    def decode(self, s: str) -> List[str]:
        words = []
        i = 0
        length = len(s)
        while i < length:
            j = i
            while s[j] != '#':
                j += 1
            word_length = int(s[i:j])
            i = j + 1
            j = i + word_length
            words.append(s[i:j])
            i = j
        return words
