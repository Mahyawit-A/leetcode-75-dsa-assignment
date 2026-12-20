class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
class Solution:
    def longestZigZag(self, root: TreeNode | None) -> int:
        longest=0
        def dfs(node):
            nonlocal longest

            if not node:
                return (-1,-1)
            left_c=dfs(node.left)
            right_c=dfs(node.right)
            left=1+left_c[1]
            right=1+right_c[0]
            longest=max(longest,left,right)
            return(left,right)
        dfs(root)
        return longest