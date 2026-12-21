class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        count1 = [0] * 26
        count2 = [0] * 26

        for char in word1:
            count1[ord(char) - ord('a')] += 1
        
        for char in word2:
            count2[ord(char) - ord('a')] += 1

        for c1, c2 in zip(count1, count2):
            if abs(c1 - c2) > 3:
                return False

        return True