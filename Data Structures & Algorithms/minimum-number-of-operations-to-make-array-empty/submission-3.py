class Solution:
    def minOperations(self, nums: List[int]) -> int:
        count = 0
        seen = {}

        for n in nums:
            if n in seen:
                seen[n] += 1
            else:
                seen[n] = 1

        for value in seen.values():
            if value == 1:
                return -1

            operations = (value + 2) // 3

            count += operations 

        return count