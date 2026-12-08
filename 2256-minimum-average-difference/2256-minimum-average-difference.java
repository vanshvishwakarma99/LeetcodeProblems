class Solution {
    public int minimumAverageDifference(int[] nums) {
        long right = 0, left = 0, min = Long.MAX_VALUE;
        int n = nums.length, ans = 0;

        for (int x : nums) right += x;

        for (int i = 0; i < n; i++) {
            left += nums[i];
            right -= nums[i];

            long avg1 = left / (i + 1);
            long avg2 = (i == n - 1) ? 0 : right / (n - i - 1);
            long diff = Math.abs(avg1 - avg2);

            if (diff < min) {
                min = diff;
                ans = i;
            }
        }
        return ans;
    }
}