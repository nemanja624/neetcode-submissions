class Solution:
    def isPalindrome(self, s, l, r):
        while l < r:
            if s[l] != s[r]:
                return False
            l += 1
            r -= 1
        return True

    def validPalindrome(self, s: str) -> bool:
        
        l = 0
        r = len(s) - 1

        while r > l:
            if s[r] != s[l]:
                return self.isPalindrome(s, l + 1, r) or self.isPalindrome(s, l, r - 1)
            else:
                r -= 1
                l += 1

        return True




        
