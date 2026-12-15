class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        result = []
        nums.sort()
        n = len(nums)
        visit = [False] *  len(nums)
        def dfs(perm):
            if len(perm) == n:
                result.append(perm.copy())
                return
            
            for index in range(n):
                if visit[index]:
                    continue
                #Duplicate and the previous is not visited meaning we already have taken duplicate into account
                if index and nums[index] == nums[index-1] and not visit[index-1]:
                    continue
                perm.append(nums[index])
                visit[index] = True
                dfs(perm)
                perm.pop()
                visit[index] = False
        
        dfs([])
        return result
