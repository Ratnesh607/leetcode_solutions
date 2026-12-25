class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        freq = {}
        ans = 0
        for i in nums:
            if i not in freq:
                freq[i] = 0
            else:
                ans += 1
                freq[i] += 1

        return ans