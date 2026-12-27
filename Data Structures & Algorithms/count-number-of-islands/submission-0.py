class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        island_count = 0
        n_rows = len(grid)
        n_cols = len(grid[0])
        visited = [[0 for _ in range(n_cols)] for _ in range(n_rows)]

        def dfs(row, col):
            if row < 0 or row > n_rows-1 or col < 0 or col > n_cols-1 or visited[row][col] or grid[row][col] == '0':
                return
            
            visited[row][col] = 1

            dfs(row+1, col)
            dfs(row-1, col)
            dfs(row, col+1)
            dfs(row, col-1)
        
        for r in range(n_rows):
            for c in range(n_cols):
                if grid[r][c] == '1' and not visited[r][c]:
                    dfs(r, c)
                    island_count += 1
        
        return island_count