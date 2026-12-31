class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        neighbours = [[1,0], [-1,0], [0,1], [0,-1]]
        queue = deque()
        fresh_count = 0
        total_minutes = 0
        n_rows , n_cols = len(grid), len(grid[0])
        
        for row in range(n_rows):
            for col in range(n_cols):
                if grid[row][col] == 2:
                    queue.append((row, col))
                elif grid[row][col] == 1:
                    fresh_count += 1
        
        while queue and fresh_count > 0:
            
            for _ in range(len(queue)):
                r, c = queue.popleft()
                for dr, dc in neighbours:
                    n_r = r+dr
                    n_c = c+dc
                    if n_r < 0 or n_r>= n_rows or n_c < 0 or n_c>= n_cols or grid[n_r][n_c] != 1:
                        continue
                    
                    grid[n_r][n_c] = 2
                    fresh_count -= 1
                    queue.append((n_r, n_c))
            total_minutes += 1
        
        return total_minutes if fresh_count == 0 else -1
