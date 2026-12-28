class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                l = max(0, i - v)
                r = min(n - 1, i + v)
                diff[l] += 1
                diff[r + 1] -= 1

        covered = [False] * n
        active = 0
        for i in range(n):
            active += diff[i]
            if active > 0:
                covered[i] = True

        ans = 0
        i = 0
        while i < n:
            if covered[i]:
                i += 1
            else:
                # Install an additional bulb at min(n - 1, i + 1), covering i, i+1, i+2
                ans += 1
                i += 3

        return ans