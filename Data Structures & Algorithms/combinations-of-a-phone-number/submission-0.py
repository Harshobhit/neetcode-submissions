class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        digits_map = {'2':'abc', '3':'def', '4':'ghi', '5':'jkl', '6':'mno', '7':'pqrs', '8':'tuv', '9':'wxyz'}
        result = []

        def dfs(digit_index, curr_arr):
            if not digits:
                return

            if len(curr_arr) == len(digits):
                result.append("".join(curr_arr.copy()))
                return
            
            letters = digits_map[digits[digit_index]]
            for index in range(0, len(letters)):
                curr_arr.append(letters[index])
                dfs(digit_index+1, curr_arr)
                curr_arr.pop()
        
        dfs(0, [])
        return result 