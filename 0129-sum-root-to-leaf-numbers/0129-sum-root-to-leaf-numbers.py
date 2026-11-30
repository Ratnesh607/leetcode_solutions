# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sumNumbers(self, root: TreeNode | None) -> int:

        def Solve(root, num):
            if not root:
                return 0

            if not root.left and not root.right:
                num = num * 10 + root.val
                return num

            num = num * 10 + root.val
            l = Solve(root.left, num)
            r = Solve(root.right, num)

            return l + r

        ans = 0
        return Solve(root, 0)