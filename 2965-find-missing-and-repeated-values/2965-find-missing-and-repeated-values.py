class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        ans = [0, 0]
        unique = set()
        for i in grid:
            for j in i:
                if j in unique:
                    ans[0] = j
                unique.add(j)

        for i in range(1, 
        len(grid) * len(grid) + 1):
            if i not in unique:
                ans[1] = i
                return ans
