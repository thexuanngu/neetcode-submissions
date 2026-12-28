class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # adjacency list
        adjList = defaultdict(set) # insertion order doesn't matter, but 
        for node1, node2 in edges:
            # maintain parent-child relationship
            adjList[node1].add(node2)
            adjList[node2].add(node1)

        # we need to build the dfs algorithm
        visited = set()

        def dfs(parent, node):
            if node in visited:
                return False
            visited.add(node)
            for child in adjList[node]:
                if child == parent: continue
                else:
                    temp_res = dfs(node, child)
                    if not temp_res: return False
            return True
        
        return dfs(-1, 0) and len(visited) == n 

                

                