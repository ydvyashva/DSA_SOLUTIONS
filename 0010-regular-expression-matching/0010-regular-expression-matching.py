class Solution(object):
    def isMatch(self, s, p):
        """
        :type s: str
        :type p: str
        :rtype: bool
        """
        m, n = len(s), len(p)
        dp = [False] * (n + 1)
        dp[n] = True

        # Empty s[m:] against p[j:]
        for j in range(n - 2, -1, -1):
            if p[j + 1] == '*':
                dp[j] = dp[j + 2]

        # Fill bottom-up by suffix of s
        for i in range(m - 1, -1, -1):
            prev_diag = dp[n]  # dp[i + 1][n]
            dp[n] = False
            for j in range(n - 1, -1, -1):
                next_diag = dp[j]  # dp[i + 1][j]
                match = p[j] == s[i] or p[j] == '.'

                if j + 1 < n and p[j + 1] == '*':
                    dp[j] = dp[j + 2] or (match and next_diag)
                else:
                    dp[j] = match and prev_diag

                prev_diag = next_diag

        return dp[0]