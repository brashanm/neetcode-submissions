class Solution:
    def isPalindrome(self, s: str) -> bool:
        alphaS = ""
        for char in s:
            if char.isalnum():
                alphaS += char
        return alphaS.lower() == alphaS.lower()[::-1]
        