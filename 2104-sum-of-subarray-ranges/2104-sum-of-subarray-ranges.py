class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        def Solve(nums):
            stack = []
            ans = 0
            for i in range(n + 1):
                while stack and (i == n or nums[stack[-1]] < nums[i]):
                    mid = stack.pop()
                    if stack:
                        left = mid - stack[-1]
                    else:
                        left = mid + 1

                    right = i - mid
                    ans += nums[mid] * left * right
                stack.append(i)
            return ans

        maxi = Solve(nums)
        mini = Solve([-i for i in nums])
        return maxi + mini