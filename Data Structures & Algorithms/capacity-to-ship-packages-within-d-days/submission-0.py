class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l = max(weights)
        r = sum(weights)
        ans = r

        while l<=r:
            m = l + (r-l)//2
            if self.check_valid(weights, days, m):
                r = m-1
                ans = m
            else:
                l = m+1
        
        return ans

    def check_valid(self, weights, days, capacity) -> bool:
        days_taken = 1
        curr_weight = 0
        for weight in weights:
            if curr_weight + weight > capacity:
                curr_weight = weight
                days_taken+=1
            else:
                curr_weight+=weight
        return days_taken <= days
        