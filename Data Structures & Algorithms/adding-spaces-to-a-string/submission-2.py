class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        res = []
        count = 0

        for i in range(len(s)):
            if count < len(spaces) and i == spaces[count]:
                res.append(" ")
                count += 1

            res.append(s[i])

        return "".join(res)