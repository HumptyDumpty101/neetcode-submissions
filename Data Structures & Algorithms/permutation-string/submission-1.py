class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if(len(s2) < len(s1)):
            return False
        char_freq = {}
        for char in s1:
            char_freq[char] = char_freq.get(char, 0) + 1
        
        permutation = {}
        k = len(s1)
        for i in range(k):
            permutation[s2[i]] = permutation.get(s2[i], 0) + 1
        
        if char_freq == permutation:
            return True
        
        start = 0
        end = k
        while end<len(s2):
            permutation[s2[start]] -= 1
            if permutation[s2[start]] == 0:
                del permutation[s2[start]]
            permutation[s2[end]] = permutation.get(s2[end], 0) + 1
            
            if char_freq == permutation:
                return True
            end+=1
            start+=1
        
        return False
        

        