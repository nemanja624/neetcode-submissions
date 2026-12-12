class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        n = len(nums)
        res = [0] * n
        prefix = 0
        suffix = 0

        for i in range(n):
            res[i] = nums[i] * i - prefix
            prefix += nums[i]

        for i in range(n - 1, -1, -1):
            res[i] += suffix - nums[i] * (n - 1 - i)
            suffix += nums[i]

        return res