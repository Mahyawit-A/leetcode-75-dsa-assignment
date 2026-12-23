class TreeNode:
    def __init__(self,val=0,left=None,right=None):
        self.val=val
        self.left=left
        self.right=right
from collections import deque
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
        queue=deque([root])
        result=[]        
        while queue:
            level_s=len(queue)
            total=0
            for i in range(level_s):
                node=queue.popleft()
                total+=node.val
                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)
            result.append(total)
        result_m=result.index(max(result))+1
        return result_m
