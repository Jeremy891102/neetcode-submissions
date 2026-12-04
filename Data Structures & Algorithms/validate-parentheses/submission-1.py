class Solution:
    def isValid(self, s: str) -> bool:
        pair = { ')':'(' ,'}':'{', ']':'['}
        stack = []
        for i in s:
            if i not in pair:
                stack.append(i)
            else:
                if len(stack)==0:
                    return False
                elif stack[-1] == pair[i]:
                    stack.pop()
                else:
                    return False
        
        if len(stack)!=0 :
            return False
        else:
            return True