class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        zero = 0
        one = 0
        for ch in t:
            if one < len(s) and s[one] == ch:
                one += 1

            if zero < len(s):
                one = max(one, zero + 1)

            if zero < len(s) and s[zero] == ch:
                zero += 1

        return zero == len(s) or one == len(s)
        