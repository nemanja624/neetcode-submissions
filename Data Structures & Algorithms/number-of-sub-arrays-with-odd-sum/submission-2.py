class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        current_sum = 0
        even = 1
        odd = 0
        count = 0

        for n in arr:
            current_sum += n

            if current_sum % 2 == 0:
                count += odd 
                even += 1
            else:
                count += even
                odd += 1

        return count