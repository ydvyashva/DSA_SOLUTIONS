class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n1, n2 = len(s1), len(s2)
        memo = {}

        def parse_lengths(s, start):
            res = []
            val = 0
            for end in range(start, min(len(s), start + 3)):
                if not s[end].isdigit():
                    break
                val = val * 10 + int(s[end])
                res.append((val, end + 1))
            return res

        def dfs(i, j, diff):
            if i == n1 and j == n2:
                return diff == 0

            state = (i, j, diff)
            if state in memo:
                return memo[state]

            ans = False

            # Expand digit interpretations on s1
            if i < n1 and s1[i].isdigit():
                for val, ni in parse_lengths(s1, i):
                    if dfs(ni, j, diff + val):
                        ans = True
                        break
            # Expand digit interpretations on s2
            elif j < n2 and s2[j].isdigit():
                for val, nj in parse_lengths(s2, j):
                    if dfs(i, nj, diff - val):
                        ans = True
                        break
            # Both at letters and aligned
            elif diff == 0:
                if i < n1 and j < n2 and s1[i] == s2[j]:
                    ans = dfs(i + 1, j + 1, 0)
            # s1 has extra wildcard length; advance s2's letter
            elif diff > 0:
                if j < n2:
                    ans = dfs(i, j + 1, diff - 1)
            # s2 has extra wildcard length; advance s1's letter
            else:
                if i < n1:
                    ans = dfs(i + 1, j, diff + 1)

            memo[state] = ans
            return ans

        return dfs(0, 0, 0)