class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        ans=0
        n=len(nums)
        for i in range(n):
            mi=mx=nums[i]
            for j in range (i+1,n):
                mi=min(mi,nums[j])
                mx=max(mx,nums[j])
                ans+=mx-mi
        return ans
