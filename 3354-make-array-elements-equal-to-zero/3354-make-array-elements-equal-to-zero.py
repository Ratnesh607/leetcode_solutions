class Solution:
    def countValidSelections(self, nums: List[int]) -> int:
        total = sum(nums)
        prefix = 0
        count = 0
        for i in nums:
            total -= i
            prefix += i
            if i == 0:
                if prefix == total:
                    count += 2
                elif abs(prefix - total) == 1:
                    count += 1

        return count
        