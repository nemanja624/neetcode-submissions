class Solution:
    def findDuplicates(self, nums: List[int]) -> List[int]:
        count = dict()
        res = []

        for n in nums:
            if n in count:
                res.append(n)
            else:
                count[n] = 1

        return res
