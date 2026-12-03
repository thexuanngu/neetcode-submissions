# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if root is None: return []
        
        queue = deque([root])
        res = []

        while queue:
            thisLevelList = []
            nextLevelList = deque([])
            while queue:
                thisLevelNode = queue.popleft()
                thisLevelList.append(thisLevelNode.val)

                if thisLevelNode.left:
                    nextLevelList.append(thisLevelNode.left)
                    
                if thisLevelNode.right:
                    nextLevelList.append(thisLevelNode.right)

            res.append(thisLevelList)
            queue = nextLevelList
        return res
