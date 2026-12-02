class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        parent = list(range(len(s)))
        def Find(x):
            if parent[x] != x:
                parent[x] = Find(parent[x])
            return parent[x]

        for a, b in pairs:
            pa = Find(a)
            pb = Find(b)
            parent[pa] = pb

        groups = {}
        for i in range(len(s)):
            p = Find(i)
            if p not in groups:
                groups[p] = []
            groups[p].append(s[i])

        for p in groups:
            groups[p].sort(reverse=True)

        ans = []

        for i in range(len(s)):
            p = Find(i)
            ans.append(groups[p].pop())

        return "".join(ans)