class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        ratio = 0
        for i in range(len(nums)):
            mx = nums[i]
            mn = nums[i]
            for j in range(i, len(nums)):
                mx = max(nums[j], mx)
                mn = min(nums[j], mn)
                ratio += mx / mn

        return ratio
        