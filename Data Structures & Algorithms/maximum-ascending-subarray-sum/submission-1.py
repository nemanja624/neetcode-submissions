class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        i = 0
        res = 0
        current = 0

        while i < len(nums):
            current += nums[i]
            res = max(res, current)

            if i < len(nums) - 1 and nums[i] >= nums[i + 1]:
                current = 0

            i += 1

        return res