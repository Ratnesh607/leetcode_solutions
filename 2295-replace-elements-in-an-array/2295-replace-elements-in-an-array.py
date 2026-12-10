class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        store = {}
        for i in range(len(nums)):
            store[nums[i]] = i

        for i in operations:
            index = store[i[0]]
            nums[index] = i[1]
            store[i[1]] = index
            del store[i[0]]

        return nums