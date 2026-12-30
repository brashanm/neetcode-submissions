class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        length = len(s1)
        left = 0
        right = length
        sorted_permutation = sorted(s1.lower())
        while right < len(s2) + 1:
            if sorted_permutation == sorted(s2[left: right].lower()):
                return True
            left += 1
            right += 1
        return False   