class Solution:
    def longestPalindrome(self, s: str) -> str:
        max_length = 0
        start = 0

        def expand(l, r):
            nonlocal max_length
            nonlocal start
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > max_length:
                    start = l
                    max_length = r - l + 1
                l -= 1
                r += 1

        for i in range(len(s)):
            expand(i, i+1) # Even
            expand(i, i) # Odd
        
        return s[start : start + max_length]