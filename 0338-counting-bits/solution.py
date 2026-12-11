class Solution:
    def countBits(self, n: int) -> list[int]:
        k=[0]*(n+1)
        for i in range(0,n+1):
            k[i]=k[i>>1]+(i&1)
        return k

           
