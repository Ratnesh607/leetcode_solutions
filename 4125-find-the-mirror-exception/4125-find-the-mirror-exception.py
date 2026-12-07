class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        nums = set(nums)
        for i in nums:
            num = 0
            temp = i
            while temp:
                num *= 10
                num += temp % 10
                temp //= 10

            if num not in nums:
                return i

        return -1