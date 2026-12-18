class Solution:
    def optimalDivision(self, nums: List[int]) -> str:
        if len(nums) == 1:
            return str(nums[0])

        if len(nums) == 2:
            return str(nums[0]) + "/" + str(nums[1])
            
        ans = [str(nums[0]), "/("]
        for i in range(1, len(nums)):
            ans.append(str(nums[i]))
            ans.append("/")

        ans[-1] = ")"
        return "".join(ans)