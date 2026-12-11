class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        result = []
        nums = [i for i in range(1, n+1)]
        def dfs(start_idx, curr_arr):
            if len(curr_arr) > k:
                return
            
            if len(curr_arr) == k:
                result.append(curr_arr.copy())
                return
            
            for index in range(start_idx, len(nums)):
                curr_arr.append(nums[index])
                dfs(index+1, curr_arr)
                curr_arr.pop()
        
        dfs(0, [])
        return result