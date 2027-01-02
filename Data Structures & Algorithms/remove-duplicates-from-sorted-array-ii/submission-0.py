class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        k = 0

        for r in range(len(nums)):
            if k < 2 or nums[r] != nums[k - 2]:
                nums[k] = nums[r]
                k += 1

        return k




        
    
            