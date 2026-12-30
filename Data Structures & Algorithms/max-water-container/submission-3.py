class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        most_area = 0
        while left < right:
            current_area = min(heights[left], heights[right]) * (right - left)
            most_area = max(most_area, current_area)
            if heights[left] <= heights[right]:
                left += 1
            else:
                right -= 1
        return most_area
