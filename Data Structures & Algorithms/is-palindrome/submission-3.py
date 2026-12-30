class Solution:
    def isPalindrome(self, s: str) -> bool:
        # A - Z = 65 - 90
        # a - z = 97 - 122

        lowered = s.lower()
        left = 0
        right = len(s) - 1
        while left < right:
            left_char = lowered[left]
            right_char = lowered[right]
            if not left_char.isalnum():
                left += 1
                continue
            if not right_char.isalnum():
                right -= 1
                continue
            if left_char != right_char:
                return False
            left += 1
            right -= 1
        return True