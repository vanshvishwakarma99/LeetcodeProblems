class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last = {}
        ans = cur = 0
        for i, c in enumerate(s, 1):
            cur += i - last.get(c, 0)
            ans += cur
            last[c] = i
        return ans
        