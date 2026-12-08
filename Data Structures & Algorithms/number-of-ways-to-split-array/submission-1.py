class Solution:
    def waysToSplitArray(self, nums: List[int]) -> int:
        current_sum = 0
        total = sum(nums)
        count = 0

        for i in range(len(nums) - 1):
            current_sum += nums[i]

            if current_sum >= total - current_sum:
                count += 1 

        return count
