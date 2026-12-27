class Solution:
    def floodFill(self, image: List[List[int]], sr: int, sc: int, color: int) -> List[List[int]]:
        exp_color = image[sr][sc]
        if exp_color == color:
            return image
        m = len(image)
        n = len(image[0])
        nodes_visited = [[0 for _ in range(n)] for _ in range(m)]
        def dfs(row, col):
            if row < 0 or row > m-1 or col < 0 or col > n-1 or nodes_visited[row][col]:
                return
            if image[row][col] != exp_color:
                return
            
            image[row][col] = color
            dfs(row+1, col)
            dfs(row-1, col)
            dfs(row, col+1)
            dfs(row, col-1)
        
        dfs(sr, sc)
        return image