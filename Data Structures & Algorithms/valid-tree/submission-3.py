class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # adjacency list
        adjList = defaultdict(set) # insertion order doesn't matter, but 
        for node1, node2 in edges:
            # maintain parent-child relationship
            adjList[node1].add(node2)
            adjList[node2].add(node1)

        if len(adjList) == n and edges == n-1: return True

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

                

                