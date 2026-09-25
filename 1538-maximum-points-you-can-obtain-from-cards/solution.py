class Solution:
    def maxScore(self, cardpoints: list[int], k: int) -> int:
       maximum=sum(cardpoints[0:k])
       ms=maximum
       n=len(cardpoints)-1
       for i in range(k,0,-1):
        maximum=maximum-cardpoints[i-1]+cardpoints[n-(k-i)]
        ms=max(ms,maximum)
       return ms                                                                  
