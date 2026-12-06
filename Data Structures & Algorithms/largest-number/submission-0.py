class Solution:
    def merge(self, left, right):
        i = 0
        j = 0
        res = []

        while i < len(left) and j < len(right):
            if left[i] + right[j] > right[j] + left[i]:
                res.append(left[i])
                i += 1
            else:
                res.append(right[j])
                j += 1
        
        while i < len(left):
            res.append(left[i])
            i += 1

        while j < len(right):
            res.append(right[j])
            j += 1

        return res

    def mergeSort(self, nums):
        if len(nums) <= 1:
            return nums

        mid = len(nums) // 2
        left = self.mergeSort(nums[:mid])
        right = self.mergeSort(nums[mid:])

        return self.merge(left, right)

    def largestNumber(self, nums: List[int]) -> str:
        strs = [str(n) for n in nums]
        strs = self.mergeSort(strs)

        if strs[0] == "0":
            return "0"

        return "".join(strs)

        


