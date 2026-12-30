class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        def checkForPermutation(s1, s2):
            return sorted(s1) == sorted(s2)

        left = 0
        right = len(s1)

        while right <= len(s2):
            window = s2[left: right]
            if checkForPermutation(s1, window):
                return True
            left += 1
            right += 1

        return False