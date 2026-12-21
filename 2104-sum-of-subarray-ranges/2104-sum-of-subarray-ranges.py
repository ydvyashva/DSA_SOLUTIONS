class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        stack = []  # stores indices
        total = 0

        # 1. Sum of subarray minimums (using sentinel at index n)
        for i in range(n + 1):
            cur = nums[i] if i < n else float("-inf")
            while stack and nums[stack[-1]] >= cur:
                mid = stack.pop()
                left = mid - (stack[-1] if stack else -1)
                right = i - mid
                total -= nums[mid] * left * right
            stack.append(i)

        # Python 2 & 3 compatible reset (replaces list.clear())
        stack = []

        # 2. Sum of subarray maximums (using sentinel at index n)
        for i in range(n + 1):
            cur = nums[i] if i < n else float("inf")
            while stack and nums[stack[-1]] <= cur:
                mid = stack.pop()
                left = mid - (stack[-1] if stack else -1)
                right = i - mid
                total += nums[mid] * left * right
            stack.append(i)

        return total