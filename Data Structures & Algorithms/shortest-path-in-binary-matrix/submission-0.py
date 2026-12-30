class Solution:
    def shortestPathBinaryMatrix(self, grid: List[List[int]]) -> int:
        if grid[0][0] != 0 or grid[-1][-1] != 0:
            return -1

        length = 1 
        n_rows, n_cols = len(grid), len(grid[0])
        queue = deque()
        visit = set()
        queue.append((0,0))
        visit.add((0,0))
        neighbours = [[1,0], [-1,0], [0,1], [0,-1], [1,1], [1,-1], [-1,1], [-1,-1]]

        while queue:
            for _ in range(len(queue)):
                r, c = queue.popleft()
                if r == n_rows - 1 and c == n_cols - 1:
                    return length
                for dr, dc in neighbours:
                    if r+dr < 0 or r+dr>=n_rows or c+dc<0 or c+dc>=n_cols:
                        continue
                    if ((r+dr), (c+dc)) in visit or grid[r+dr][c+dc] == 1:
                        continue
                    
                    queue.append((r+dr, c+dc))
                    visit.add((r+dr, c+dc))
            length += 1
        
        return -1