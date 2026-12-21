class Solution:
    def maxAscendingSum(self, nums: List[int]) -> int:
        i = 0
        res = 0
        current = 0

        while i < len(nums):
            print(nums[i])
            current += nums[i]

            if i < len(nums) - 1 and nums[i] >= nums[i + 1]:
                res = max(res, current)
                current = 0

            res = max(res, current)

            i += 1

        return res