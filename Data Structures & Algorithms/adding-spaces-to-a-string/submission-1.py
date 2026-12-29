class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        res = ""
        count = 0
        insert = " "

        for i in range(len(s)):
            pos = i + count
            if count < len(spaces) and i == spaces[count]:
                res += " "
                count += 1

            res += s[i]

        return res