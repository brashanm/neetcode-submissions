class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix_array = []
        prefix = 1
        for num in nums:
            prefix *= num
            prefix_array.append(prefix)
        
        postfix_array = []
        postfix = 1
        for num in nums[::-1]:
            postfix *= num
            postfix_array.append(postfix)
        postfix_array.reverse()
        
        result = []
        for index in range(len(nums)):
            pre = prefix_array[index - 1] if index > 0 else 1
            post = postfix_array[index + 1] if index < len(nums) - 1 else 1
            result.append(pre * post)
        return result




