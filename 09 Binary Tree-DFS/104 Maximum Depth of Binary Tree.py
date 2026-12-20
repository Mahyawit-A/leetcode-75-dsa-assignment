class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
class Solution:
    def maxDepth(self,root:TreeNode | None)->int:
        if root is None:
            return 0
        left_D=self.maxDepth(root.left)
        right_D=self.maxDepth(root.right)
        Maximum_D=max(left_D,right_D)+1
        return Maximum_D