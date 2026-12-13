class Solution:
    def superPow(self, a: int, b: list[int]) -> int:
        ans = 1
        for i in b:
            ans = (ans ** 10 * a ** i) % 1337

        return ans