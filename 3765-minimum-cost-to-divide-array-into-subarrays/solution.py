from itertools import accumulate

class Solution:
    def minimumCost(self,nums:list[int],cost:list[int],k:int)->int:
        n=len(nums)
        pn=list(accumulate(nums,initial=0))
        pc=list(accumulate(cost,initial=0))
        dp=[0]*(n+1)
        for i in range(n-1,-1,-1):
            dp[i]=min(
                pn[j+1]*(pc[j+1]-pc[i])+k*(pc[n]-pc[i])+dp[j+1]
                for j in range(i,n)
            )   
        return dp[0]

