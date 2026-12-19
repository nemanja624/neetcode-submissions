class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        current_sum = 0
        res = 0
        seen = {0: -1}

        for i in range(len(nums)):
            if nums[i] == 0:
                current_sum -= 1
            else:
                current_sum += 1

            if current_sum in seen:
                res = max(res, i - seen[current_sum])
            else:
                seen[current_sum] = i

        return res




