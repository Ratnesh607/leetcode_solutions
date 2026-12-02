class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        a = 0
        b = 0
        for i in nums:
            if i > a:
                a, b = i, a
            elif b <= i:
                b = i

        if a < b * 2:
            return -1

        for i in range(len(nums)):
            if nums[i] == a:
                return i