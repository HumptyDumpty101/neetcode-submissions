class Solution:
    def search(self, nums: list[int], target: int) -> int:
        n = len(nums)
        left, right = 0, n-1

        while left<=right:
            mid = int(left + (right-left)/2)
            
            candidate = nums[mid]
            if candidate == target:
                return mid
            elif candidate<target:
                left = mid+1
            else:
                right = mid-1
        return -1