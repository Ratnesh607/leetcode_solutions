class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * n
        for i in range(n):
            v = lights[i]
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                if r + 1 < n:
                    diff[r + 1] -= 1

        ans = 0
        curr = 0
        count = 0
        for i in range(n):
            curr += diff[i]
            if curr == 0:
                count += 1
            else:
                ans += (count + 2) // 3
                count = 0

        ans += (count + 2) // 3
        return ans