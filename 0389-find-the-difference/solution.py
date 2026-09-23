class Solution:
    def findTheDifference(self, s: str, t: str) -> str:
        k=set()
        for i in range(0,len(s)):
            for j in range(0,len(t)):

                if j not in k and s[i]==t[j]:
                    k.add(j)
                    break
        for j in range(0,len(t)):
            if j not in k:
                return t[j]

