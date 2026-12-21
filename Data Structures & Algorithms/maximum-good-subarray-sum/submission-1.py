class Solution:
    def maximumSubarraySum(self, nums: List[int], k: int) -> int:
        res = float('-inf')
        prefix = 0
        best = {}

        for n in nums:
            for target in (n + k, n - k):
                if target in best:
                    res = max(res, prefix + n - best[target])

            if n not in best or prefix < best[n]:
                best[n] = prefix

            prefix += n

        return 0 if res == float('-inf') else res






