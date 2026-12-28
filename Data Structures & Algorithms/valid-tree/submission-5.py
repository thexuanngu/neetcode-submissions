class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1: return False
        # adjacency list
        adjList = defaultdict(set) 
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
                if not dfs(node, child): return False
            return True
        
        return dfs(-1, 0) and len(visited) == n 

                

                