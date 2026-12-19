class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        
        while l < r:
            mid = int(l + (r-l)/2)
            if self.checkRun(mid, piles, h):
                r = mid
            else:
                l = mid+1
        
        return l

    def checkRun(self, k, piles, h) -> bool:
        hour = 0
        for pile in piles:
            hour += (pile + k -1) // k
        
        return hour <=h
        