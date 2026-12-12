class Solution:

    def encode(self, strs: List[str]) -> str:
        for idx,word in enumerate(strs):
            length = len(word)
            strs[idx] = str(length) + '#' + word
        
        result = "".join(strs)
        return result

    def decode(self, s: str) -> List[str]:
        i = 0
        result = []

        while i<len(s):
            j = i
            while s[j] != '#':
                j+=1
            
            length = int(s[i:j])
            
            word = s[j+1: j+1+length]

            result.append(word)

            i = j+1+length
        return result