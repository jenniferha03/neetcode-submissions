# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.count = 0	
	
        def dfs(node, max_val):
            if node == None:
                return
            
            # print(node.val, max_val)
            # print(self.count)
            if node.val >= max_val: 
                self.count += 1	
                max_val = node.val 
            
            dfs(node.left, max_val)	# dfs(3, 2)
            dfs(node.right, max_val) # dfs(4, 2)
        
        print(root.val)
        dfs(root, float('-inf'))
        return self.count