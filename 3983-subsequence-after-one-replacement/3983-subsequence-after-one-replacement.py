class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m, n = len(s), len(t)
        if m > n:
            return False

        inf = n + 1

        pref = [inf] * (m + 1)
        pref[0] = 0
        j = 0
        for i, ch in enumerate(s):
            while j < n and t[j] != ch:
                j += 1
            if j == n:
                break
            j += 1
            pref[i + 1] = j

        if pref[m] <= n:
            return True

        suff = [inf] * (m + 1)
        suff[m] = 0
        j = n - 1
        for i in range(m - 1, -1, -1):
            ch = s[i]
            while j >= 0 and t[j] != ch:
                j -= 1
            if j < 0:
                break
            j -= 1
            suff[i] = n - 1 - j

        return any(pref[i] + 1 + suff[i + 1] <= n for i in range(m))
