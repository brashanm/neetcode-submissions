class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0

        left = 0
        right = 1

        unique = set()
        unique.add(s[left])

        solution = 1

        while right < len(s):
            if s[right] in unique:
                unique.discard(s[left])
                left += 1
            else:
                unique.add(s[right])
                right += 1
            solution = max(solution, right - left)
                

        return solution