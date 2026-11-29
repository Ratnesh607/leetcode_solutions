class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent = list(range(n))
        def Find(x):
            if parent[x] != x:
                parent[x] = Find(parent[x])
            return parent[x]

        ans = []
        for u, v in requests:
            pu = Find(u)
            pv = Find(v)
            if pu == pv:
                ans.append(True)
                continue

            flag = True
            for x, y in restrictions:
                px = Find(x)
                py = Find(y)
                if (pu == px and pv == py) or (pu == py and pv == px):
                    flag = False
                    break

            ans.append(flag)
            if flag:
                parent[pu] = pv

        return ans