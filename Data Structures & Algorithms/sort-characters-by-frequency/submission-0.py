class Solution:
    def frequencySort(self, s: str) -> str:
        res = ""
        count = dict()

        for char in s:
            if char in count:
                count[char] += 1
            else:
                count[char] = 1

        for key, val in sorted(count.items(), key=lambda x: x[1], reverse=True):
            res += key * val

        return res

        

