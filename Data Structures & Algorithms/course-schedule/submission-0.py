class GraphNode:
    def __init__(self, val):
        self.val = val
        self.neighbours = []

class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj_list = {}
        
        for index in range(numCourses):
            adj_list[index] = GraphNode(index)
    
        for src, dest in prerequisites:
            adj_list[src].neighbours.append(adj_list[dest])
        
        visited = set()
        
        def dfs(node):
            if node in visited:
                return -1
            
            visited.add(node)
            for neighbour in node.neighbours:
                if dfs(neighbour) == -1:
                    return -1
            visited.remove(node)
            node.neighbours = []
        


        for c in range(numCourses):
            if dfs(adj_list[c]) == -1:
                return False
        return True