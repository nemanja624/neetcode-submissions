class Solution:
    def backspaceCompare(self, s: str, t: str) -> bool:
        i = len(s) - 1
        j = len(t) - 1
        countS = 0
        countT = 0
        resS = ""
        resT = ""

        while i >= 0:
            if s[i] == "#":
                countS += 1

            if s[i] != "#":
                if countS > 0:
                    countS -= 1
                else:
                    resS += s[i]

            i -= 1

        while j >= 0:
            if t[j] == "#":
                countT += 1

            if t[j] != "#":
                if countT > 0:
                    countT -= 1
                else:
                    resT += t[j]

            j -= 1

        return resS == resT



            
