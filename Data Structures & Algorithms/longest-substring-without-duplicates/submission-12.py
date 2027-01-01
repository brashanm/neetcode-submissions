class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        right = 0
        seen = set()
        maxLength = 0
        while right < len(s):
            if s[right] not in seen:
                seen.add(s[right])
                right += 1
                maxLength = max(maxLength, right - left)
            else:
                seen.discard(s[left])
                left += 1
        return maxLength

                
            