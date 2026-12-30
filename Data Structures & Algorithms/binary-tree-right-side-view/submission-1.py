# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        
        q = deque()
        q.append(root)

        result = []

        while q:
            qLen = len(q)
            level = []

            for index in range(qLen):
                current = q.popleft()
                level.append(current)
                if current.left:
                    q.append(current.left)
                if current.right:
                    q.append(current.right)

            result.append(level[-1].val)

        return result


