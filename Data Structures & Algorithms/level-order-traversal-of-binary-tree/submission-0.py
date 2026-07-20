# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

from collections import deque


class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        
        level_order = []

        queue = deque([root])

        if not root:
            return []

        while queue:
            level_size = len(queue)
            level = []

            for _ in range(level_size):

                cur = queue.popleft()
                level.append(cur.val)

                if cur.left:
                    queue.append(cur.left)

                if cur.right:
                    queue.append(cur.right)
            
            level_order.append(level)

        return level_order
