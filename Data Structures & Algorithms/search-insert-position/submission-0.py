class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        l = 0
        r = len(nums)-1
        ans = r+1
        while l<=r:
            m = l + (r-l)//2
            element = nums[m]

            if element == target:
                return m
            elif element>target:
                r = m-1
                ans = m
            else:
                l = m+1
        
        return ans;
        