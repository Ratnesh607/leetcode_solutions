class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        def GCD(x, y):
            while y:
                x, y = y, x % y
            return x

        def LCM(x, y):
            return (x * y) // GCD(x, y)

        ab = LCM(a, b)
        bc = LCM(b, c)
        ac = LCM(a, c)
        abc = LCM(ab, c)
        l = 1
        r = 2 * 10**9
        while l < r:
            mid = (l + r) // 2
            count = (mid // a + mid // b + mid // c
                     - mid // ab - mid // bc - mid // ac
                     + mid // abc)

            if count >= n:
                r = mid
            else:
                l = mid + 1

        return l