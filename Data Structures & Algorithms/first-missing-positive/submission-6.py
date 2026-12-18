class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        largest = max(nums)

        if largest <= 0:
            return 1

        start = 1

        seen = set()

        for n in nums:
            seen.add(n)

        for val in range(start, largest):
            if val not in seen:
                return val

        return largest + 1