# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        self.res=0
        def dfs(curr):
            if curr is None:
                return 0
            left=dfs(curr.left)
            right=dfs(curr.right)
            
            self.res=max(self.res,left+right)
            return 1+max(left,right) #normal height
        dfs(root)
        return self.res       
#time=o(n)
# space=o(h) this is a memory to remember the calls thats it, like at last node u have the parents before in the stack call so that is equal to the height of the tree