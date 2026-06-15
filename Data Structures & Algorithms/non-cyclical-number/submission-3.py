class Solution:
    def isHappy(self, n: int) -> bool:
        visit = set()
        while n not in visit:
            visit.add(n)
            n = self.sumOfSquares(n)

            if n == 1:
                return True
        return False


    def sumOfSquares(self, num):
        sq_sum = 0

        while num > 0:
            digit = num % 10 
            sq_sum += (digit ** 2)
            num = num // 10
        return sq_sum
