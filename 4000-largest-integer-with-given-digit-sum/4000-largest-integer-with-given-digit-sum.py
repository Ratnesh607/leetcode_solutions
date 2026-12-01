class Solution:
    def largestInteger(self, n: int, s: int) -> int:
        if s == 0:
            return 0

        if s > 9 * n:
            return -1

        ans = 0
        while s >= 9:
            ans *= 10
            ans += 9
            n -= 1
            s -= 9

        if s:
            ans *= 10
            ans += s
            n -= 1

        while n:
            ans *= 10
            n -= 1

        return ans

        