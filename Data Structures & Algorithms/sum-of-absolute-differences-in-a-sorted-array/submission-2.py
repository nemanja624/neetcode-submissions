class Solution:
    def getSumAbsoluteDifferences(self, nums: List[int]) -> List[int]:
        res = [0] * len(nums)
        prefix = 0
        suffix = 0

        for i in range(len(nums)):
            res[i] += i * nums[i] - prefix
            prefix += nums[i]
        
        for i in range(len(nums) -1, -1, -1):
            res[i] += suffix - (len(nums) - 1 - i) * nums[i]
            suffix += nums[i]

        return res