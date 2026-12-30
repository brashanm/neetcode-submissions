class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        letterCount = {}

        for index in range(len(s)):
            if s[index] in letterCount:
                letterCount[s[index]] += 1
            else:
                letterCount[s[index]] = 1
        
        for index in range(len(t)):
            if t[index] in letterCount:
                letterCount[t[index]] -= 1
            else:
                letterCount[t[index]] = -1
        
        for value in letterCount.values():
            if value != 0:
                return False

        return True