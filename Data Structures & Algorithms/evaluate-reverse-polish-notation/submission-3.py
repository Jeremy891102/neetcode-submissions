class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        result = []
    
        for i in tokens:
            if i not in('+', '-', '*','/'):
                result.append(i)
            if i in ('+', '-', '*','/'):
                r = int(result.pop())
                l = int(result.pop())
                if i == '+':
                    x = int(l + r)
                elif i =='-':
                    x = int(l - r)
                elif i =='*':
                    x = int(l * r)
                elif i =='/':
                    x = int(l / r)
                result.append(x)

        return int(result[0])