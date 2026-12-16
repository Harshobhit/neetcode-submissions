class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []
        def dfs(start_index, curr_combo, total):
            if total > target:
                return 
            if total == target:
                result.append(curr_combo.copy())
                return
            
            for index in range(start_index, len(candidates)):
                if index > start_index and candidates[index] == candidates[index-1]:
                    continue
                
                if total + candidates[index] > target:
                    return
                curr_combo.append(candidates[index])
                dfs(index+1, curr_combo, total + candidates[index])
                curr_combo.pop()
        
        dfs(0, [], 0)
        return result