class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        result = ""
        for i in range(n):
            # Odd length palindrome
            left, right = i, i
            while left >= 0 and right < n and s[left] == s[right]:
                if (right - left + 1) > len(result):
                    result = s[left: right + 1]
                left -= 1
                right += 1 
            # Even length palindrome
            left, right = i, i + 1
            while left >= 0 and right < n and s[left] == s[right]:
                if (right - left + 1) > len(result):
                    result = s[left: right + 1]
                left -= 1
                right += 1
        return result

        n = len(s)
        def expand(left, right):
            while left >= 0 and right <= n - 1 and s[left] == s[right]:
                left -= 1
                right += 1
            return s[left + 1: right]
        
        result = ""
        for i in range(n):
            odd = expand(i, i)
            even = expand(i, i + 1)
            if len(odd) > len(result):
                result = odd
            if len(even) > len(result):
                result = even
        return result
