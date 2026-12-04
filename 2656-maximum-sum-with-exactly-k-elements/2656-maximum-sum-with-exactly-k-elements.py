class Solution:
    def maximizeSum(self, nums: List[int], k: int) -> int:
        max_el = max(nums)
        total = max_el

        for i in range(1, k):
            total += max_el + i

        return total
