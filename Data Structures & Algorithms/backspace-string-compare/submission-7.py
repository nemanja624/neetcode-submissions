class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        stackS = []
        stackT = []

        for i in range(len(s)):
            if s[i].isalpha():
                stackS.append(s[i])
            elif s[i] == "#" and stackS:
                stackS.pop()

        for i in range(len(t)):
            if t[i].isalpha():
                stackT.append(t[i])
            elif t[i] == "#" and stackT:
                stackT.pop()

        if stackT == stackS:
            return True
        else:
            return False
            

            
