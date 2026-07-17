# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:


# We know these things:
# 1. first element of preorder is always root
# 2. position of root in inorder splits that array into left and right subtree
# 3. we can again use that information from the inorder to determine which is left child and right child in the preorder array


# If no nodes (base case)

        if not preorder or not inorder:
            return None

# From what I understand, this class creates a node so it will give null every time it doesn't get any children when I try to build a tree using it.

        root = TreeNode(preorder[0])
        mid = inorder.index(preorder[0])

# Now we build the tree bit by bit such by giving it left subtree and right subtree one by one.
# Recursive call

        root.left = self.buildTree(preorder[1:mid+1], inorder[:mid])
        root.right = self.buildTree(preorder[mid+1:], inorder[mid+1:])

        return root
