class Solution:
    def minBishopMoves(self, source: list[int], target: list[int]) -> int:
        if ((source[0] % 2) == (source[1] % 2) and (target[0] % 2) != (target[1] % 2)) or ((source[0] % 2) != (source[1] % 2) and (target[0] % 2) == (target[1] % 2)):
            return -1

        if abs(source[0] - target[0]) == abs(source[1] - target[1]):
            return 1

        return 2