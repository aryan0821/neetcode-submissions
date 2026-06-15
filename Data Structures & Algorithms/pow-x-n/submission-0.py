class Solution:
    def myPow(self, x: float, n: int) -> float:
        res = 1.0
        neg = False
        if n < 0:
            n *= -1
            neg = True
        while n > 0:
            res *= x
            n -= 1
        if neg:
            return 1.0/res
        return res