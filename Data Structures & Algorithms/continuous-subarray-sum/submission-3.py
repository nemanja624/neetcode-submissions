class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        current_sum = 0
        seen = {0: -1}

        for i, n in enumerate(nums):
            current_sum += n
            ostatak = current_sum % k

            if ostatak in seen:
                if i - seen[ostatak] >= 2:
                    return True
            else:
                seen[ostatak] = i

        return False

