class Solution:
    def prefixCount(self, words: List[str], pref: str) -> int:
        res = 0
        for word in words:
            if len(word) < len(pref):
                continue

            length = len(pref)

            beginningOfWord = word[0:length]
            if beginningOfWord == pref:
                res += 1
            else:
                continue
        
        return res