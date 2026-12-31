# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        
        self.result=1
        if p is None and q is None:
            return True
        if p is None or q is None:
            return False
        
        def dfs(curr1,curr2):
            if curr1 is None and curr2 is None:
                return 
            if curr1 is None or curr2 is None:
                self.result=0
                return None
            
            if curr1.val!=curr2.val:
                self.result=0
            
            left=dfs(curr1.left,curr2.left)
            right=dfs(curr1.right,curr2.right)
            
            return left and right
        dfs(p,q)
        return True if self.result==1 else False            