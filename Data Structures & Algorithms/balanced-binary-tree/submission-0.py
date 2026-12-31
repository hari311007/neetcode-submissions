# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        if root is None:
            return True
        self.result=1
        def dfs(curr):
            if curr is None:
                return 0
            left=dfs(curr.left)
            right=dfs(curr.right)
            if left-right>1 or right-left>1:
                self.result=0
            return 1+max(left,right)
        dfs(root)
        return True if self.result==1 else False
            
        