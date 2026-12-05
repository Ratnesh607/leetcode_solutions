class Solution:
    def resultingString(self, s: str) -> str:
        ans = []
        for i in s:
            if ans:
                diff = abs(ord(ans[-1]) - ord(i))
                if diff == 1 or diff == 25:
                    ans.pop()
                    continue

            ans.append(i)
            
        return "".join(ans)