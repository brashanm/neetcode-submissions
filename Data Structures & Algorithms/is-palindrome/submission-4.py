class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1
        while left < right:
            left_letter = s[left].lower()
            right_letter = s[right].lower()
            if not left_letter.isalnum():
                left += 1
                continue
            if not right_letter.isalnum():
                right -= 1
                continue
            if left_letter != right_letter:
                return False
            left += 1
            right -= 1
        return True