class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        mp = {}
        for a, b in mappings:
            if a not in mp:
                mp[a] = set()
            mp[a].add(b)

        for i in range(len(s) - len(sub) + 1):
            flag = True
            for j in range(len(sub)):
                if s[i + j] != sub[j] and s[i + j] not in mp.get(sub[j], set()):
                    flag = False
                    break

            if flag:
                return True

        return False