class Solution:
    def integerBreak(self, n: int) -> int:
        if n <= 3:
            return n - 1
        three = n // 3
        extra = n % 3
        if extra == 1:
            three -= 1
            extra = 4

        if extra == 0:
            extra = 1

        return (3**three) * extra