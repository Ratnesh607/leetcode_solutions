class Solution:
    def squareIsWhite(self, coordinates: str) -> bool:
        x = ord(coordinates[0]) - ord("a") + 1
        y = ord(coordinates[1]) - ord("0")

        return (x + y) % 2 == 1 