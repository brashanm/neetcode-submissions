class Solution:
    def trap(self, height: List[int]) -> int:
        left_max = [0] * len(height)
        right_max = [0] * len(height)

        current_left_max = 0
        for i in range(len(height)):
            left_max[i] = current_left_max
            current_left_max = max(height[i], current_left_max)        
        current_right_max = 0
        for i in range(len(height) - 1, -1, -1):
            right_max[i] = current_right_max
            current_right_max = max(height[i], current_right_max)
        solution = [0] * len(height)

        for index in range(len(height)):
            minimum = min(left_max[index], right_max[index])
            solution[index] = minimum - height[index] if minimum - height[index] > 0 else 0
        
        return sum(solution)

