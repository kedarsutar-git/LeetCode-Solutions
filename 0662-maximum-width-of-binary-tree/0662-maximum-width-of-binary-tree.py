# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def widthOfBinaryTree(self, root: TreeNode | None) -> int:
        if root is None:
            return 0
 
        ans = 0
        queue: deque[tuple[TreeNode, int]] = deque([(root, 0)])

        while queue:
            level_size = len(queue)
            level_start = queue[0][1]
            first = 0
            last = 0
 
            for i in range(level_size):
                node, stored_position = queue.popleft()
                position = stored_position - level_start
 
                if i == 0:
                    first = position
 
                if i == level_size - 1:
                    last = position
 
                if node.left is not None:
                    queue.append((node.left, 2 * position + 1))
 
                if node.right is not None:
                    queue.append((node.right, 2 * position + 2))
 
            ans = max(ans, last - first + 1)
 
        return ans