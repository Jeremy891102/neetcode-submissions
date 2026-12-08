class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        need = dict()
        if len(s) != len(t):
            return False
        for i in s:
            need[i] = need.get(i,0)+1

        for c in t:
            if need.get(c,0)>0:
                need[c] = need.get(c)-1
            else: 
                return False
        return True
            