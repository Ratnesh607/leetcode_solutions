class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        ans = 0
        for i in range(len(s)):
            index = ord(s[i]) - ord('a')
            ans += (i - last[index]) * (len(s) - i)
            last[index] = i
            
        return ans