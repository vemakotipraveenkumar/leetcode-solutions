class Solution:
    def appealSum(self, s: str) -> int:
        ans=0
        curr=0
        last_pos=[-1]*26
        for i,ch in enumerate (s):
            idx=ord(ch)-ord('a')
            curr+=i-last_pos[idx]
            ans+=curr
            last_pos[idx]=i
        return ans
