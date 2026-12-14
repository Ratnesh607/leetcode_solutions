class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        digitSum = 0
        squareSum = 0
        while n:
            digitSum += n % 10
            squareSum += (n % 10) ** 2
            n //= 10

        return (squareSum - digitSum) >= 50
        
