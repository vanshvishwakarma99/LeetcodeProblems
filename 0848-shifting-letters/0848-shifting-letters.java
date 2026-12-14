class Solution {
    public String shiftingLetters(String s, int[] shifts) {
        char[] chars = s.toCharArray();
        int totalShifts = 0;

        for (int i = chars.length - 1; i >= 0; i--) {
            totalShifts = (totalShifts + shifts[i]) % 26;
            chars[i] = (char) ((chars[i] - 'a' + totalShifts) % 26 + 'a');
        }

        return new String(chars);
    }
}