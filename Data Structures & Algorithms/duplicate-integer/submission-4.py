class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        # example: [1, 2, 3, 4, 3] -> True
        # example 2: [1, 2, 3, 4] -> False
        # Quick questions: is the array sorted?

        ourset = set()
        for num in nums:
            if num in ourset:
                return True
            ourset.add(num)
        return False