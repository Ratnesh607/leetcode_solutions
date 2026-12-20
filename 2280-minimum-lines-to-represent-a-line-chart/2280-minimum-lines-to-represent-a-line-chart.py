class Solution:
    def minimumLines(self, stockPrices: list[list[int]]) -> int:
        n = len(stockPrices)
        if n == 1:
            return 0

        stockPrices.sort()
        ans = 1
        for i in range(2, n):
            x1 = stockPrices[i - 2][0]
            y1 = stockPrices[i - 2][1]
            x2 = stockPrices[i - 1][0]
            y2 = stockPrices[i - 1][1]
            x3 = stockPrices[i][0]
            y3 = stockPrices[i][1]
            dx1 = x2 - x1
            dy1 = y2 - y1
            dx2 = x3 - x2
            dy2 = y3 - y2
            if dy1 * dx2 != dy2 * dx1:
                ans += 1

        return ans
        