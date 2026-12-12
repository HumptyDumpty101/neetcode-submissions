class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        count = 1
        max_sequence = 0
        i = 0
        for item in num_set:
            if item-1 not in num_set:
                count = 1
                while item + count in num_set:
                    count += 1
                max_sequence = max(max_sequence, count)
                
        
        return max_sequence
        