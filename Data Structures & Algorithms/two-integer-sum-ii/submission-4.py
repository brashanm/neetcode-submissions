class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1
        while left < right:
            left_number = numbers[left]
            right_number = numbers[right]
            if target > left_number + right_number:
                left += 1
            elif target < left_number + right_number:
                right -= 1
            else:
                return [left + 1, right + 1]
        return []