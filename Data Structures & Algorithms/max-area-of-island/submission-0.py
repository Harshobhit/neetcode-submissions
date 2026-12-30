class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        n_rows = len(grid)
        n_cols = len(grid[0])

        def dfs(row, col) -> int:
            if row < 0 or row > n_rows-1 or col < 0 or col > n_cols-1 or grid[row][col] == 0:
                return 0
            
            grid[row][col] = 0

            down = dfs(row+1, col)
            up = dfs(row-1, col)
            right = dfs(row, col+1)
            left = dfs(row, col-1)

            return 1 + down + up + right+ left
        
        max_area = 0
        for r in range(n_rows):
            for c in range(n_cols):
                if grid[r][c] == 1:
                    max_area = max(max_area, dfs(r,c))
        
        return max_area