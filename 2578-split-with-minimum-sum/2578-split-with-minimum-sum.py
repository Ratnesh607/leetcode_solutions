class Solution:
    def splitNum(self, num: int) -> int:
        nums = []
        while num:
            nums.append(num % 10)
            num //= 10

        nums.sort()
        num1 = 0
        num2 = 0
        for i in range(len(nums)):
            if i % 2:
                num1 = num1 * 10 + nums[i]
            else:
                num2 = num2 * 10 + nums[i]

        return num1 + num2