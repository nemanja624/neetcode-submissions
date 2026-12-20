class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        res = []

        for i in range(len(nums)):
            n = abs(nums[i])
            idx = n - 1

            if nums[idx] < 0:
                res.append(n)
            else:
                nums[idx] = -nums[idx]
            
        return res