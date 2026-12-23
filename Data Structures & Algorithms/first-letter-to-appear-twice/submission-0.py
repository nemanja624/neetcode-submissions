class Solution:
    def repeatedCharacter(self, s: str) -> str:
        seen = {}

        for char in s:
            if char in seen:
                seen[char] += 1
            else:
                seen[char] = 1

            if seen[char] > 1:
                return char