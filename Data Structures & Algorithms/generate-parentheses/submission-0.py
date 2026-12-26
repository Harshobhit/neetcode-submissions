class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        result = []

        def backtrack(curr, open_count, closed_count):
            if open_count == closed_count == n:
                result.append("".join(curr))
            
            if open_count < n:
                curr.append('(')
                backtrack(curr, open_count+1, closed_count)
                curr.pop()
            if closed_count < open_count:
                curr.append(')')
                backtrack(curr, open_count, closed_count+1)
                curr.pop()
            
        backtrack([], 0, 0)
        return result