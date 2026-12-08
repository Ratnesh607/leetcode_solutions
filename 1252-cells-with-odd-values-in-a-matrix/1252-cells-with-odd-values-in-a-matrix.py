class Solution:
    def oddCells(self, m: int, n: int, indices: list[list[int]]) -> int:
        matrix = [[0] * n for _ in range(m)]
        for i in indices:
            for j in range(n):
                matrix[i[0]][j] += 1

            for j in range(m):
                matrix[j][i[1]] += 1

        ans = 0
        for i in matrix:
            for j in i:
                if j % 2:
                    ans += 1

        return ans
        