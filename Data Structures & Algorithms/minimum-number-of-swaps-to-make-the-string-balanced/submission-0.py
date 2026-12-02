class Solution:
    def minSwaps(self, s: str) -> int:
        close = 0
        maxClose = 0

        for b in s:
            if b == "]":
                close += 1
            elif b == "[":
                close -= 1

            maxClose = max(maxClose, close)

        return (maxClose + 1) // 2  