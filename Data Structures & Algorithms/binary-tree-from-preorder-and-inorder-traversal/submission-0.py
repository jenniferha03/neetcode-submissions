# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_map = {}
        for i in range(len(inorder)):
            inorder_map[inorder[i]] = i

        self.preorder_idx = 0

        def dfs(first, last):
            if first > last: 
                return None

            root = TreeNode(preorder[self.preorder_idx])
            inorder_root_idx = inorder_map[root.val]
            self.preorder_idx += 1 

            root.left = dfs(first, inorder_root_idx-1)
            root.right = dfs(inorder_root_idx + 1, last)
            return root

        return dfs(0, len(preorder)-1)
