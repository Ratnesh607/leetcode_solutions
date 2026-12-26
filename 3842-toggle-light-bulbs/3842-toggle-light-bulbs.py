class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        onBulbs = []
        check = [0] * 101
        for i in range(len(bulbs)):
            check[bulbs[i]] += 1

        for i in range(101):
            if check[i] % 2 == 1:
                onBulbs.append(i)
        return onBulbs
