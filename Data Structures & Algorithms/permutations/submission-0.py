class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        def dfs(curr_arr, pick):
            if len(curr_arr) == len(nums):
                result.append(curr_arr.copy())
                return
            
            for index in range(len(nums)):
                if not pick[index]:
                    curr_arr.append(nums[index])
                    pick[index] = True
                    dfs(curr_arr, pick)
                    curr_arr.pop()
                    pick[index] = False
        
        dfs([], [False]*len(nums))

        return result