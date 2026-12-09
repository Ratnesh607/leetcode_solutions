class Solution:
    def sumOfEncryptedInt(self, nums: List[int]) -> int:

        def encrypted(x):
            max_digit = 0
            count = 0
            while x:
                max_digit = max(max_digit, x % 10)
                count += 1
                x //= 10

            for i in range(count):
                x *= 10
                x += max_digit

            return x

        total = 0
        for i in nums:
            total += encrypted(i)

        return total
        