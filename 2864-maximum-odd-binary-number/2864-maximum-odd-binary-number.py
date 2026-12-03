class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        temp = []
        one = 0
        zero = 0
        for i in s:
            if i == "1":
                one += 1
            else:
                zero += 1

        ans = []
        one -= 1
        while one:
            ans.append("1")
            one -= 1

        while zero:
            ans.append("0")
            zero -= 1

        ans.append("1")
        return "".join(ans)
        