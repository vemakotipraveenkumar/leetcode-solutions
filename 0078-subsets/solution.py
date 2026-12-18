class Solution:
    def subsets(self,nums: list[int]) -> list[list[int]]:
        res=[]
        sub=[]
        def fun(i):
            if i==len(nums):
                res.append(sub.copy())
                return
            sub.append(nums[i])
            fun(i+1)
            sub.pop()
            fun(i+1)
        fun(0)
        return res
