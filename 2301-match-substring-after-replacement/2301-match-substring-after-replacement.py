class Solution(object):
    def matchReplacement(self, s, sub, mappings):
        """
        :type s: str
        :type sub: str
        :type mappings: List[List[str]]
        :rtype: bool
        """
        n, m = len(s), len(sub)
        if m > n:
            return False

        # ASCII lookup table for O(1) replacement checks
        allowed = [[False] * 128 for _ in range(128)]
        for old_c, new_c in mappings:
            allowed[ord(old_c)][ord(new_c)] = True

        s_ord = [ord(c) for c in s]
        sub_ord = [ord(c) for c in sub]

        for i in range(n - m + 1):
            matched = True
            for j in range(m):
                sc = s_ord[i + j]
                tc = sub_ord[j]
                if sc != tc and not allowed[tc][sc]:
                    matched = False
                    break
            if matched:
                return True

        return False