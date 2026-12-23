class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
class Solution:
    def searchBST(self, root: TreeNode | None, val: int) -> TreeNode | None:
        if root is None:
            return None
        if val<root.val:
            left=self.searchBST(root.left)
            return left
        elif val>root.val:
            right=self.searchBST(root.right)
            return right
        else:
            return root