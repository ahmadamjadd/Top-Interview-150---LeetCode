from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        
        ans = []
        
        def bfs(node):
            q = deque([node])
            while q:
                tmp_ans = []
                for _ in range(len(q)):
                    tmp_node = q.popleft()
                    tmp_ans.append(tmp_node.val)
                    if tmp_node.left:
                        q.append(tmp_node.left)
                    if tmp_node.right:
                        q.append(tmp_node.right)
                ans.append(tmp_ans)
                
        bfs(root)
        return ans
