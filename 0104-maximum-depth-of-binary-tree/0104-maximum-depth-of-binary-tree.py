# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        res = 0
        if not root:
            return res

        q = collections.deque()
        q.append(root)

        while q:
            length = len(q)
# Beats 100%
            for _ in range(length):
                helo = q.popleft()
                if helo:
                    if helo.left:
                        q.append(helo.left)
                    if helo.right:
                        q.append(helo.right)
            res += 1

        return res