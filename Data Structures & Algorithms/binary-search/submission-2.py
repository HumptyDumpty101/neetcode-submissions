class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        if n == 1 and target == nums[0]:
            return 0
        left, right = 0,n-1

        while left<=right:
            mid = int(left + (right-left)/2)
            candidate = nums[mid]
            if candidate == target:
                return mid
            elif candidate<target:
                left+=1
            else:
                right = mid-1
        
        return -1