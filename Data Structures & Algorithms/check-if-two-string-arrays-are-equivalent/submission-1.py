class Solution:
    def arrayStringsAreEqual(self, word1: List[str], word2: List[str]) -> bool:
        word1 = "".join(word1)
        word2 = "".join(word2)

        if len(word1) != len(word2):
            return False

        i = 0
        j = 0

        while i < len(word1) and j < len(word2):
            if word1[i] != word2[j]:
                return False

            i += 1
            j += 1

        return True