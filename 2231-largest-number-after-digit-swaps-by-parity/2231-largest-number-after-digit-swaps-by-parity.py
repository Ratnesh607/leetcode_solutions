class Solution:
    def largestInteger(self, num: int) -> int:
        nums = []
        while num:
            nums.append(num%10)
            num //= 10
        
        even = []
        odd = []
        for i in nums:
            if i % 2:
                odd.append(i)
            else:
                even.append(i)

        odd.sort()
        even.sort()
        ans = 0
        for i in range(len(nums) - 1, -1, -1):
            if nums[i] % 2:
                ans = ans * 10 + odd.pop()
            else:
                ans = ans * 10 + even.pop()
                

        return ans

        