# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        heap = []
        heapq.heapify(heap)

        def dfs(node):
            if not node:
                return
            
            heapq.heappush(heap, node.val)
            dfs(node.left)
            dfs(node.right)
        
        dfs(root)

        for _ in range(k - 1):
            if heap:
                heapq.heappop(heap)
        
        return heap[0]
        