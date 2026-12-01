class Solution:
    def maximizeExpressionOfThree(self, nums: List[int]) -> int:
        a = float("-inf")
        b = float("-inf")
        c = float("inf")

        for i in nums:
            if a < i:
                a, b = i, a
            elif b < i:
                b = i

            c = min(c, i)

        return a + b - c