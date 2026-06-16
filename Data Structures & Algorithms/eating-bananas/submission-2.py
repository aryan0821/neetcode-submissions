class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        r1, r2 = 1, max(piles)
        res = r2
        while r1 <= r2: 
            mid = r1 + (r2 - r1) // 2
            hours = 0
            for i in range(len(piles)):
                hours += math.ceil(piles[i] / mid)
            if hours <= h:
                res = mid
                r2 = mid - 1
            else:
                r1 = mid + 1
        return res