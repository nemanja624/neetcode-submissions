class Solution:
    def checkSubarraySum(self, nums: List[int], k: int) -> bool:
        current_sum = 0
        seen = {0: -1}

        for i, n in enumerate(nums):
            current_sum += n
            rest = current_sum % k

            if rest in seen:
                length = i - seen[rest]
                if length >= 2:
                    return True
            else:
                seen[rest] = i

        return False