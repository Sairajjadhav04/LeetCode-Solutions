class Solution(object):
    def magicalString(self, n):
        if n == 0:
            return 0
        s = [1, 2, 2]
        i = 2
        num = 1
        count = 1
        while len(s) < n:
            for j in range(s[i]):
                if len(s) == n:
                    break
                s.append(num)
                if num == 1:
                    count += 1
            num = 3 - num
            i += 1
        return count


        