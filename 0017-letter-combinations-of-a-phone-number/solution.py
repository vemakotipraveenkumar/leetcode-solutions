class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        res=[]
        phone={
            "2":"abc",
            "3":"def",
            "4":"ghi",
            "5":"jkl",
            "6":"mno",
            "7":"pqrs",
            "8":"tuv",
            "9":"wxyz"
        }
        def fun(i,currs):
            if len (currs)==len(digits):
                res.append(currs)
                return
            for ch in (phone[digits[i]]):
                fun(i+1,currs+ch)
        if digits:
            fun(0,"")
        return res
        
