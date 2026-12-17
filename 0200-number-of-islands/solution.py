class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        def fun(r,c):
            if r<0 or c<0 or r>=len(grid) or c>=len(grid[0]) or grid[r][c]!="1":
                return
            grid[r][c]="2"
            fun(r-1,c)
            fun(r+1,c)
            fun(r,c-1)
            fun(r,c+1)
        count=0
        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j]=="1":
                    count+=1
                    fun(i,j)
        return count
