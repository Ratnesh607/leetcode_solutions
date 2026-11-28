# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
        def Solve(root):
            if not root:
                return 

            root.left, root.right = root.right, root.left

            Solve(root.left)
            Solve(root.right)

        Solve(root)
        return root