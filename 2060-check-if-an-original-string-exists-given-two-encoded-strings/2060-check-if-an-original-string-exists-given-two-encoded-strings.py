class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m = len(s2)
        dp = {}
        def Solve(i, j, diff):
            if i == n and j == m:
                return diff == 0

            if (i, j, diff) in dp:
                return dp[(i, j, diff)]

            if i < n and s1[i].isdigit():
                num = 0
                for k in range(i, min(i + 3, n)):
                    if not s1[k].isdigit():
                        break

                    num = num * 10 + int(s1[k])
                    if Solve(k + 1, j, diff + num):
                        dp[(i, j, diff)] = True
                        return True

            if j < m and s2[j].isdigit():
                num = 0
                for k in range(j, min(j + 3, m)):
                    if not s2[k].isdigit():
                        break

                    num = num * 10 + int(s2[k])
                    if Solve(i, k + 1, diff - num):
                        dp[(i, j, diff)] = True
                        return True

            if diff == 0 and i < n and j < m:
                if s1[i].isalpha() and s2[j].isalpha():
                    if s1[i] == s2[j]:
                        if Solve(i + 1, j + 1, diff):
                            dp[(i, j, diff)] = True
                            return True

            if diff > 0 and j < m and s2[j].isalpha():
                if Solve(i, j + 1, diff - 1):
                    dp[(i, j, diff)] = True
                    return True

            if diff < 0 and i < n and s1[i].isalpha():
                if Solve(i + 1, j, diff + 1):
                    dp[(i, j, diff)] = True
                    return True

            dp[(i, j, diff)] = False
            return False
        return Solve(0, 0, 0)