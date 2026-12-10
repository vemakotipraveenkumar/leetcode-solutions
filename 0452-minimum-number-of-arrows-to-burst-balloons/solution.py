class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        n=len(points)
        points.sort(key=lambda x:x[1])
        arrow=1
        end=points[0][1]
        for i in range(1,n):
            if points[i][0]>end:
                arrow+=1
                end=points[i][1]
        return arrow

