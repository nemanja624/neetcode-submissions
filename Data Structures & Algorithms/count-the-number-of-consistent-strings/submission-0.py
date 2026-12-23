class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        res = 0
        consistent = 0

        for word in words:
            for char in word:
                if char not in allowed:
                    consistent = 0
                    break
                else:
                    consistent = 1

            res += consistent

        return res