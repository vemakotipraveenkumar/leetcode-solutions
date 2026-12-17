class Solution:
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        old_color=image[sr][sc]
        if old_color==color:
            return image
        def dfs(r,c,image):
            if r<0 or c<0 or r>=len(image) or c>=len(image[0]) or image[r][c]!=old_color:
                return
            image[r][c]=color
            dfs(r-1,c,image)
            dfs(r+1,c,image)
            dfs(r,c-1,image)
            dfs(r,c+1,image)
        dfs(sr,sc,image)    
        return image
