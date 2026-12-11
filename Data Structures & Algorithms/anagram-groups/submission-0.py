class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for item in strs:
            freq = [0]*26
            for char in item:
                idx = (ord(char) - ord('a'))
                freq[idx] += 1
            freq = tuple(freq)

            groups.setdefault(freq, []).append(item)
        return list(groups.values())
        