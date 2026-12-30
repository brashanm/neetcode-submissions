class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        lower = 0
        higher = len(numbers) - 1
        while (lower < higher):
            current = numbers[lower] + numbers[higher]
            if (current < target):
                lower += 1
            elif (current > target):
                higher -= 1
            else:
                return [lower + 1, higher + 1]
        
        