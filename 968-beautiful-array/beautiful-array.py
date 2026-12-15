class Solution(object):
    def beautifulArray(self, n):  
        def solve(n):
            if n == 1:
                return [1]
            odd = solve((n + 1) // 2)
            even = solve(n // 2)
            result = []
            for x in odd:
                result.append(2 * x - 1)
            for x in even:
                result.append(2 * x)
            return result
        return solve(n)