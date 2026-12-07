class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        i = 0
        j = 0
        length = 0
        start = -1

        while i < len(haystack):
            if haystack[i] == needle[j]:
                length += 1
                i += 1
                j += 1
            else:
                length = 0
                i = i - j + 1
                j = 0
                start = -1

            if length == len(needle):
                return i - len(needle)

        return -1
            