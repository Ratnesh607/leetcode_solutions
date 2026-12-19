class Solution:
    def minOperations(self, n: int) -> int:
        half = n // 2
        if n == half * 2:
            return half ** 2
        return (half ** 2) + half