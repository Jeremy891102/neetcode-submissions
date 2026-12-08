class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        length = len(s1)
        need = {}
        l,r=0, length-1

        for i in s1:
            need[i] = need.get(i,0)+1

        for c in s2[0:length]:
            if c in need:
                need[c] -=1
    
        while r < len(s2):
            if all(v == 0 for v in need.values()):
                return True
            if r+1 < len(s2):
                if s2[l] in need:
                    need[s2[l]]+=1
                if s2[r+1] in need:
                    need[s2[r+1]]-=1
            l+=1
            r+=1
        return False