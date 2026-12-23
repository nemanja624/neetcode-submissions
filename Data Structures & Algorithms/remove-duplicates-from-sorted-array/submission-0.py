class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        res = []
        k = 0
        l = 0
        r = 1

        while r < len(nums):
            while nums[l] == nums[r]:
                r += 1

                if r >= len(nums):
                    return l + 1

            nums[l + 1] = nums[r]

            l += 1
            r += 1

        return l + 1

            


