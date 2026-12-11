class Solution:
    def wordSubsets(self, words1: List[str], words2: List[str]) -> List[str]:
        res = []
        need = [0] * 26

        for s2 in words2:
            temp = [0] * 26

            for char in s2:
                temp[ord(char) - ord('a')] += 1

            for c in range(26):
                need[c] = max(need[c], temp[c])

        for s1 in words1:
            count = [0] * 26

            for char in s1:
                count[ord(char) - ord('a')] += 1

            have = True

            for c in range(26):
                if count[c] < need[c]:
                    have = False
                    break
            
            if have:
                res.append(s1)

        return res
        


