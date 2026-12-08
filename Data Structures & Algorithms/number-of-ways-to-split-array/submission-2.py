class Solution:
    def waysToSplitArray(self, nums: List[int]) -> int:
        left = 0
        total = sum(nums)
        count = 0

        for i in range(len(nums) - 1):
            left += nums[i]
            right = total - left

            if left >= right:
                count += 1 

        return count 
