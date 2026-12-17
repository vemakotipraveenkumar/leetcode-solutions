class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n
        left, right = [2] * n, [2] * n
        left[0] = right[-1] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
        res = max(max(left[:-1]), max(right[1:])) + 1
        for i in range(1, n - 1):
            if (nums[i + 1] - nums[i - 1]) % 2 == 0:
                d = (nums[i + 1] - nums[i - 1]) // 2
                l_len = left[i - 1] if i >= 2 and nums[i - 1] - nums[i - 2] == d else 1
                r_len = right[i + 1] if i + 2 < n and nums[i + 2] - nums[i + 1] == d else 1
                res = max(res, l_len + r_len + 1)
        return res

