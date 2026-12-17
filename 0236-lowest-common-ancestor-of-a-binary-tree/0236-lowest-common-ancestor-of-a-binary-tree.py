# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        def helper(node):
            if not node:
                return None
            
            if node == p or node == q:
                return node
            
            left = helper(node.left)
            right = helper(node.right)

            if left and not right:
                return left
            elif not left and right:
                return right
            elif left and right:
                return node

        return helper(root)