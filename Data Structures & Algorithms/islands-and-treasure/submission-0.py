class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        #Multi Source BFS ingenious!.
        queue = deque()
        visited = set()
        n_rows, n_cols = len(grid), len(grid[0])
        neighbours = [[1,0], [-1,0], [0,1], [0,-1]]

        for r in range(n_rows):
            for c in range(n_cols):
                if grid[r][c] == 0:
                    queue.append((r,c))
                    visited.add((r,c))
        step = 0
        while queue:
            for _ in range(len(queue)):
                r,c = queue.popleft()
                grid[r][c] = step
                for dr, dc in neighbours:
                    n_dr = r + dr
                    n_dc = c + dc
                    if n_dr < 0 or n_dr >= n_rows or n_dc < 0 or n_dc >= n_cols or\
                        (n_dr,n_dc) in visited or grid[n_dr][n_dc] == -1:
                        continue
                    
                    visited.add((n_dr,n_dc))
                    queue.append((n_dr, n_dc))
            step += 1
        
                    
