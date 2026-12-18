# from collections import defaultdict
from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        # level_dict=defaultdict(list)

        # def dfs(root, level):
        #     if not root:
        #         return

        #     level_dict[level].append(root.val)
        #     bfs(root.left, level + 1)
        #     bfs(root.right, level + 1)
        
        # dfs(root, 0)
        # return list(level_dict.values())

        traversal = deque()
        traversal.append(root)
        res = []

        while traversal:
            qlen = len(traversal)
            level = []
            for i in range(qlen):
                node = traversal.popleft()
                if node:
                    level.append(node.val)
                    traversal.append(node.left)
                    traversal.append(node.right)
            if level:
                res.append(level)
        return res