class Solution:
    def zeroFilledSubarray(self, nums: List[int]) -> int:
        count = 0
        streak = 0
        i = 0

        while i < len(nums):
            if nums[i] == 0:
                count += 1
                streak += 1
            else:
                streak = 0

            if streak > 1:
                count -= 1
                count += streak
            
            i += 1
        
        return count