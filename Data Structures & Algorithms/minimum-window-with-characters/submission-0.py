class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""

        char_freq = {}
        start = -1
        
        for char in t:
            if char not in s:
                return ""
            char_freq[char] = char_freq.get(char, 0) + 1
            
        substring_freq = {}

        need = len(char_freq)
        have = 0

        min_len = float('inf')
        result = ""
        left = 0

        for right in range(len(s)):
            char = s[right]

            substring_freq[char] = substring_freq.get(char,0)+1

            if char in char_freq and substring_freq[char] == char_freq[char]:
                have+=1
            while have == need:
                if right - left + 1 < min_len:
                    min_len = right-left+1
                    result = s[left:right+1]
                left_char = s[left]
                substring_freq[left_char] -=1

                if left_char in char_freq and substring_freq[left_char] < char_freq[left_char]:
                    have-=1
                left+=1
        return result