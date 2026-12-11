import java.util.Arrays;

class Solution {
    public boolean canMakeSubsequence(String s, String t) {
        int m = s.length();
        int n = t.length();
        if (m > n) {
            return false;
        }

        int inf = n + 1;

        int[] pref = new int[m + 1];
        Arrays.fill(pref, inf);
        pref[0] = 0;

        int j = 0;
        for (int i = 0; i < m; i++) {
            char ch = s.charAt(i);
            while (j < n && t.charAt(j) != ch) {
                j++;
            }
            if (j == n) {
                break;
            }
            j++;
            pref[i + 1] = j;
        }

        if (pref[m] <= n) {
            return true;
        }

        int[] suff = new int[m + 1];
        Arrays.fill(suff, inf);
        suff[m] = 0;

        j = n - 1;
        for (int i = m - 1; i >= 0; i--) {
            char ch = s.charAt(i);
            while (j >= 0 && t.charAt(j) != ch) {
                j--;
            }
            if (j < 0) {
                break;
            }
            j--;
            suff[i] = n - 1 - j;
        }

        for (int i = 0; i < m; i++) {
            if (pref[i] + 1 + suff[i + 1] <= n) {
                return true;
            }
        }

        return false;
    }
}
