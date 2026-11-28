# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: TreeNode | None, targetSum: int) -> bool:
        if not root:
            return False

        def Solve(root, total, target):
            if not root:
                return False

            total += root.val
            if not root.left and not root.right:
                return total == target

            return Solve(root.left, total, target) or Solve(root.right, total, target)

        return Solve(root, 0, targetSum)