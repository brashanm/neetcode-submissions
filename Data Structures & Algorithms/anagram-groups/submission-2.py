class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagrams = dict()
        for string in strs:
            word = "".join(sorted(string.lower()))
            if word in anagrams:
                anagrams[word].append(string)
            else:
                anagrams[word] = [string]
        return anagrams.values()