class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # [1, 2, 8, 48]
        # [48, 48, 24, 6]

        pre_current = 1
        pre = []
        for num in nums:
            pre_current *= num
            pre.append(pre_current)

        post_current = 1
        post = []
        for num in nums[::-1]:
            post_current *= num
            post.append(post_current)

        post.reverse()

        output = []
        for index in range(len(nums)):
            before = pre[index - 1] if index - 1 >= 0 else 1
            after = post[index + 1] if index + 1 < len(nums) else 1
            output.append(before * after)
        
        return output

