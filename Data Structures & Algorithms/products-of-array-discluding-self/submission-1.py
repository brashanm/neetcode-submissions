class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = []
        current_prefix = 1
        for num in nums:
            current_prefix *= num
            prefix.append(current_prefix)
        
        postfix = []
        current_postfix = 1
        for num in nums[::-1]:
            current_postfix *= num
            postfix.append(current_postfix)
        postfix.reverse()

        result = []
        for index in range(len(nums)):
            pre = prefix[index - 1] if index > 0 else 1
            post = postfix[index + 1] if index < len(nums) - 1 else 1
            result.append(pre * post)
        return result