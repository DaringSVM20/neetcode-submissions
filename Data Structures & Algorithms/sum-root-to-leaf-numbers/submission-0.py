# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: Optional[TreeNode]) -> int:
        
        # Genuis question, I love the solution I saw from NeetCode on this one.
        # I'm still just gonna go ahead and code this entirely on my own, taking heavy inspiration though.

        def dfs(cur, sum):

            if not cur:
                return 0
            # If there's no current traversed value, return 0 as the sum

            sum = sum*10 + cur.val
            # This is how you create the number you want, since if the tree goes 4 → 2 → 1, you want 4 then 4*10 + 2 then 42*10 + 1 = 421. This computation happens at every step.

            if not cur.left and not cur.right:
                return sum
            # This handles the leaf nodes. If no left/right child exists, return the sum uptill that point. That's your root-to-leaf number required.

            return dfs(cur.left, sum) + dfs(cur.right, sum)
            # Recursive call so the function finds out other sums by itself.

        return dfs(root, 0)