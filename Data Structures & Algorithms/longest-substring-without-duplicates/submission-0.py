class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        char_set = set()
        n = len(s)
        start = 0
        count_max = 0
        count = 0
        for i in range(n):
            if s[i] not in char_set:
                char_set.add(s[i])
                count+=1
                count_max = max(count_max, count)
            else:
                j = start
                while s[i] in char_set:
                    char_set.remove(s[j])
                    j+=1
                    count-=1
                char_set.add(s[i])
                count+=1
                start = j
        
        return count_max

        