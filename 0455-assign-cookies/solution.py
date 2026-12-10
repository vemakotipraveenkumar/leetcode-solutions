class Solution:
    def findContentChildren(self,g:list[int],s:list[int])->int:
        if not s:
            return 0   
        g.sort()
        s.sort()
        if s[-1] < g[0]:
            return 0   
        cookie_iter=iter(s)
        content_children = 0
        for greed in g:
            for cookie in cookie_iter:
                if cookie>= greed:
                    content_children+=1
                    break
            else:
                break
                
        return content_children

