class Solution:
    def numOfSubarrays(self, arr: List[int]) -> int:
        count = 0
        even = 1
        odd = 0
        current_sum = 0

        for i, n in enumerate(arr):

            current_sum += n

            if current_sum % 2 == 0:
                count += odd
                even += 1
            else:
                count += even
                odd += 1

        return count
                    
