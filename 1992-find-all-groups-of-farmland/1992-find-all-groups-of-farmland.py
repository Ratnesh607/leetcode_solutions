class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m = len(land)
        n = len(land[0])
        visited = [[False] * n for _ in range(m)]
        ans = []
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        for i in range(m):
            for j in range(n):
                if land[i][j] == 1 and not visited[i][j]:
                    q = deque([(i, j)])
                    visited[i][j] = True
                    minRow = maxRow = i
                    minCol = maxCol = j
                    while q:
                        r, c = q.popleft()
                        minRow = min(minRow, r)
                        maxRow = max(maxRow, r)
                        minCol = min(minCol, c)
                        maxCol = max(maxCol, c)
                        for dr, dc in directions:
                            nr = r + dr
                            nc = c + dc
                            if 0 <= nr < m and 0 <= nc < n:
                                if land[nr][nc] == 1 and not visited[nr][nc]:
                                    visited[nr][nc] = True
                                    q.append((nr, nc))

                    ans.append([minRow, minCol, maxRow, maxCol])

        return ans