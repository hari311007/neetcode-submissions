# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:

        def issame(curr1,curr2):
            if curr1 is None and curr2 is None:
                return True
            if curr1 is None or curr2 is None:
                return False
            if curr1.val!=curr2.val:
                return False
            left=issame(curr1.left,curr2.left)
            right=issame(curr1.right,curr2.right)
            return left and right
            
        if issame(root,subRoot):
            return True
        if subRoot is None:
            return True
        if root is None:
            return False

        return( (self.isSubtree(root.left,subRoot)) or (self.isSubtree(root.right,subRoot)))
        

            
        