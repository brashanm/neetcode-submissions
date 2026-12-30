class Solution:
    def maxArea(self, heights: List[int]) -> int:
        lower = 0
        higher = len(heights) - 1
        currentMax = 0
        while (lower < higher):
            height = min(heights[lower], heights[higher])
            base = higher - lower
            area = base * height
            currentMax = max(currentMax, area)
            if (heights[lower] < heights[higher]):
                lower += 1
            elif (heights[lower] >= heights[higher]):
                higher -= 1
            # else:
            #     if (heights[lower + 1] > heights[higher - 1]):
            #         lower += 1
            #     else:
            #         higher -= 1
        return currentMax
        