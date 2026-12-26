class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []

        def isPalindrome(start_index, end_index):
            sub_str = s[start_index:end_index]
            return sub_str == sub_str[::-1]
        
        def backtrack(curr, start_index):
            if start_index == len(s):
                result.append(curr.copy())
                return
            
            for index in range(start_index, len(s)):
                if isPalindrome(start_index, index+1):
                    curr.append(s[start_index:index+1])
                    backtrack(curr, index+1)
                    curr.pop(-1)
        backtrack([], 0)
        return result