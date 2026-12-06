class Solution:
    def buyChoco(self, prices: List[int], money: int) -> int:
        a = float("inf")
        b = float("inf")
        for i in prices:
            if i < a:
                a, b = i, a
            elif i < b:
                b = i

        if a + b <= money:
            return money - (a + b)

        return money