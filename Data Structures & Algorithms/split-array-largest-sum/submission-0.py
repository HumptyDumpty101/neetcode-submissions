class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        l = max(nums)
        r = sum(nums)
        while l<=r:
            m = l+(r-l)//2

            if self.checkSum(nums, k, m):
                r = m-1
            else:
                l = m+1
        
        return l
        
    
    def checkSum(self, nums, k, target_sum) -> bool:
        arrayCount = 1
        sum = 0
        for num in nums:
            curr_sum = sum+num
            if curr_sum > target_sum:
                arrayCount+=1
                sum = num
            else:
                sum= curr_sum
        
        return arrayCount<=k
        