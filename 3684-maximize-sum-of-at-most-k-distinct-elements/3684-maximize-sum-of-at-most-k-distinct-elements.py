class Solution:
    def maxKDistinct(self, nums: List[int], k: int) -> List[int]:
        nums = set(nums)
        nums = list(nums)
        nums.sort()
        return nums[-1: (-k - 1): -1]