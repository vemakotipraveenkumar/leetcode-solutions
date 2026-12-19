# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        l1=[]
        l2=[]
        def fun(root,level,l1,l2):
            if root is None:
                return 0
            if level not in l1:
                l1.append(level)
                l2.append(root.val)
            fun(root.right,level+1,l1,l2)
            fun(root.left,level+1,l1,l2)
        fun(root,0,l1,l2)
        return l2
    
