class Solution:
    def countPrimeSetBits(self, left: int, right: int) -> int:
        result=0
        for i in range(left,right+1):
            count1=bin(i).count('1')
            if count1 >1:
                for j in range(2,count1):
                    if count1 % j==0:
                        break
                else:
                        result +=1
        return result
