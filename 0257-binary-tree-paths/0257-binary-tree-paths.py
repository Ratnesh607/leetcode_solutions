# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def binaryTreePaths(self, root: TreeNode | None) -> list[str]:
        def Solve(root, ans, path):
            if not root:
                return

            if not root.left and not root.right:
                path += str(root.val)
                ans.append(path)
                return

            path += str(root.val) + "->"
            Solve(root.left, ans, path)
            Solve(root.right, ans, path)

            return ans

        ans = []
        Solve(root, ans, "")
        return ans
        