class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        pair_store = {}
        for idx, num in enumerate(nums):
            pair = target - num
            if pair in pair_store.keys():
                return [idx, pair_store[pair]] if idx<pair_store[pair] else [pair_store[pair], idx]
            if(pair_store.get(num, -1) == -1):
                pair_store[num] = idx
            
            

        