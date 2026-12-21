class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return dp[m][n]
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return dp[m][n]

        # dp[i][j] = LCS length between
        # the first i characters of text1
        # and the first j characters of text2.
        #
        # Extra row and column represent an empty string.
        # LCS with an empty string is always 0.
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        # Build the table from top-left to bottom-right.
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                # If characters match, include this character
                # and add 1 to the LCS of the previous prefixes.
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = 1 + dp[i - 1][j - 1]
                # If characters don't match, skip one character
                # from either text1 or text2 and take the maximum.
                else:
                    dp[i][j] = max(
                        dp[i - 1][j],
                        dp[i][j - 1]
                    )
        # dp[m][n] contains the LCS length of both full strings.
        return dp[m][n]
