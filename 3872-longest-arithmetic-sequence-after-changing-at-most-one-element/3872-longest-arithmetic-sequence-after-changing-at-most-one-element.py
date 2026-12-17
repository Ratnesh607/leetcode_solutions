class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        diff = [0] * n
        for i in range(1, n):
            diff[i] = nums[i] - nums[i - 1]

        left = [2] * n
        right = [2] * n
        left[0] = 1
        right[n - 1] = 1
        for i in range(2, n):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        for i in range(n - 3, -1, -1):
            if diff[i + 1] == diff[i + 2]:
                right[i] = right[i + 1] + 1

        ans = 3
        for i in range(n):
            ans = max(ans, left[i], right[i])
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)

            if i > 0 and i < n - 1:
                d = nums[i + 1] - nums[i - 1]
                if d % 2 == 0:
                    d //= 2
                    count = 3
                    if i > 1 and diff[i - 1] == d:
                        count += left[i - 1] - 1

                    if i < n - 2 and diff[i + 2] == d:
                        count += right[i + 1] - 1

                    ans = max(ans, count)

        return ans