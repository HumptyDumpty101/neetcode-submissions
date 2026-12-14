class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        start = 0
        permutation = {}
        char_freq_original = {}
        for char in s1:
            char_freq_original[char] = char_freq_original.get(char, 0) + 1
        for i in range(len(s2)):
            if s2[i] not in char_freq_original:
                permutation = {}
                start = i+1
                continue
            
            permutation[s2[i]] = permutation.get(s2[i], 0) + 1
            while permutation.get(s2[i],0) > char_freq_original[s2[i]]:
                permutation[s2[start]]-=1
                start+=1
            
            if i - start + 1 == k:
                return True
        
        return False


        