class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        if root is None:
            return None
        if root==p or root==q:
            return root
        left=self.lowestCommonAncestor(root,p,q)
        right=self.lowestCommonAncestor(root,p,q)
        if right or left:
            return root
        return left or right
                             