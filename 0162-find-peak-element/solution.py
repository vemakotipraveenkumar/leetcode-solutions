class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        n = len(nums) - 1
        if n == 0:
            return 0
        elif nums[0] > nums[1]:
            return 0
        elif nums[n] > nums[n - 1]:
            return n    
        l = 1
        r = n - 1
        while l <= r:
            m = l + (r - l) // 2
            if nums[m - 1] < nums[m] > nums[m + 1]:
                return m
            elif nums[m] < nums[m - 1]:
                r = m - 1
            else:
                l = m + 1
        return -1

