class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = [[] for _ in range(numCourses)]
        for src, dest in prerequisites:
            adj[src].append(dest)

        visited = set()

        def dfs(node):
            if node in visited:
                return False
            if not adj[node]:          # already confirmed safe
                return True
            visited.add(node)
            for neighbour in adj[node]:
                if not dfs(neighbour):
                    return False
            visited.remove(node)
            adj[node] = []             # memoize: proven cycle-free
            return True

        return all(dfs(c) for c in range(numCourses))