class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        maxArea = 0
        while left < right:
            left_height = heights[left]
            right_height = heights[right]
            area = min(left_height, right_height) * (right - left)
            maxArea = max(maxArea, area)
            if left_height > right_height:
                right -= 1
            else:
                left += 1
        return maxArea