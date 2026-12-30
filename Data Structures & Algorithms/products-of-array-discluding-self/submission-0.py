class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        currentPrefix = 1
        for num in nums:
            currentPrefix *= num
            prefix.append(currentPrefix)

        postfix = []
        currentPostfix = 1
        for num in nums[::-1]:
            currentPostfix *= num
            postfix.append(currentPostfix)
        postfix.reverse()
        
        solution = []
        for i in range(len(nums)):
            pre = prefix[i - 1] if i > 0 else 1
            post = postfix[i + 1] if i < len(nums) - 1 else 1
            solution.append(pre * post)
    
        return solution

