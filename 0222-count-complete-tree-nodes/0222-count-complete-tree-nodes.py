# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def countNodes(self, root: TreeNode | None) -> int:
        def Solve(root):
            if not root:
                return 0

            left = 0
            right = 0
            curr = root
            while curr:
                left += 1
                curr = curr.left

            curr = root
            while curr:
                right += 1
                curr = curr.right

            if left == right:
                return (2 ** left) - 1

            return Solve(root.left) + Solve(root.right) + 1

        return Solve(root)

            