class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        
        sub = set()
        max_len = 0
        l, r = 0, 0

        while l <= r and r < len(s):

            if s[r] not in sub:
                r+=1
                sub = s[l:r]
                if len(sub) > max_len:

                    max_len = len(sub)
            else:
                l+=1
                if len(sub) > max_len:
                    max_len = len(sub)
                sub = s[l:r]


        return max_len