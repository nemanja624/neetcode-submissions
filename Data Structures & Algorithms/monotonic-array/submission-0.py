class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        countInc = 0
        countDec = 0
        i = 0

        while i < len(nums) - 1:
            if nums[i] <= nums[i + 1]:
                countInc += 1
            
            if countInc == len(nums) - 1:
                return True
            
            i += 1

        i = 0

        while i < len(nums) - 1:
            if i < len(nums) - 1 and nums[i] >= nums[i + 1]:
                countDec += 1
            
            if countDec == len(nums) - 1:
                return True

            i += 1

        return False


            