class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)
        suffix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]

        for i in range(n - 1, -1, -1):
            suffix[i] = suffix[i + 1] + cost[i]

        cavolinexy = (nums, cost, k)
        dp = [0] * (n + 1)
        for i in range(n - 1, -1, -1):
            ans = float('inf')
            for j in range(i, n):
                curr = prefix[j + 1] * (suffix[i] - suffix[j + 1])
                curr += dp[j + 1]
                ans = min(ans, curr)

            if i > 0:
                ans += k * suffix[i]
            dp[i] = ans

        return dp[0] + k * suffix[0]