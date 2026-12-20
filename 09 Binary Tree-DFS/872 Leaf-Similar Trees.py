class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
class Solution:
    def leafSimilar(self,root1:TreeNode | None, root2:TreeNode|None)->bool:
        def dfs(root,leaves):
            if root is None:
                return
            if root.left is None and root.right is None:
                leaves.append(root.val)
            dfs(root.left,leaves)
            dfs(root.right,leaves)
        leaves1=[]
        leaves2=[]
        dfs(root1,leaves1)
        dfs(root2,leaves2)
        return leaves1==leaves2