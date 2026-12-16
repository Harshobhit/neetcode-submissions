class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        n_rows = len(board)
        n_cols = len(board[0])
        visited = [[False for _ in range(n_cols)] for _ in range(n_rows)]

        def dfs(curr_index, row_index, col_index):
            if row_index < 0 or row_index >= n_rows or col_index < 0 or col_index >= n_cols:
                return False
            
            if visited[row_index][col_index] or board[row_index][col_index] != word[curr_index]:
                return False
            
            if curr_index == len(word) - 1:
                return True
            
            visited[row_index][col_index] = True
            res = (dfs(curr_index+1, row_index, col_index+1) or 
                   dfs(curr_index+1, row_index, col_index-1) or 
                   dfs(curr_index+1, row_index+1, col_index) or 
                   dfs(curr_index+1, row_index-1, col_index))
            visited[row_index][col_index] = False

            return res
        
        for row in range(n_rows):
            for col in range(n_cols):
                if dfs(0, row, col):
                    return True
        return False