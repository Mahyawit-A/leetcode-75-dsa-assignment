class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
class Solution:
    def deleteNode(self, root: TreeNode | None, key: int) -> TreeNode | None:
        if root is None:
            return None
        if key < root.val:
            root.left=self.deleteNode(root.left,key)
        elif key > root.val:
            root.right=self.deleteNode(root.right,key)
        else:
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left
            else:
                pre=root.left
                while pre.right:
                    pre=pre.right
                root.val=pre.val
                root.left=self.deleteNode(root.left,pre.val)
        return root