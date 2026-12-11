class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        store = {}
        for char in s:
            store[char] = store.get(char, 0) + 1
        
        for char in t:
            store[char] = store.get(char, 0) - 1
            if(store[char]<0):
                return False
        
        for key,value in store.items():
            if value>0:
                return False
        return True
        