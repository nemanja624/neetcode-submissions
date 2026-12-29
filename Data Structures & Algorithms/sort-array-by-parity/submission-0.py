class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        l = 0
        r = 0

        while r < len(nums):
            if nums[l] % 2 != 0 and nums[r] % 2 != 0:
                r += 1

            elif nums[l] % 2 != 0 and nums[r] % 2 == 0:
                nums[l], nums[r] = nums[r], nums[l]
                r += 1
                l += 1

            elif nums[l] % 2 == 0 and nums[r] % 2 == 0:
                r += 1
                l += 1

            else:
                r += 1
                l += 1

        return nums

            