# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumOfLeftLeaves(self, root: TreeNode | None) -> int:
        def Solve(root):
            if not root:
                return 0

            r = Solve(root.right)
            if root.left and not root.left.left and not root.left.right:
                return root.left.val + r

            return Solve(root.left) + r
            
        return Solve(root)  