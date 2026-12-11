class Solution:
    def partitionString(self, s: str) -> int:
        res = 1
        count = {}

        for char in s:
            last = char
            if char in count:
                count[char] += 1
                res += 1
                count.clear()
                count[last] = 1
            else:
                count[char] = 1

        return res