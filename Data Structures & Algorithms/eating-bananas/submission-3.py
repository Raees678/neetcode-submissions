import math
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        def hours_taken(rate):
            res = 0
            for pile in piles:
                res += math.ceil(pile/rate)
            return res

        low = 1
        high = max(piles)

        while low < high:
            mid = (low + high) // 2
            hours = hours_taken(mid)
            if hours <= h:
                high = mid
            else:
                low = mid + 1
        
        return low
