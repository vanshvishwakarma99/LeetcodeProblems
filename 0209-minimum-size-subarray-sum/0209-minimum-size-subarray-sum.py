class Solution:
  def minSubArrayLen(self, target: int, nums: list[int]) -> int:
    ans = left = s = 0
    for right, x in enumerate(nums):
      s += x
      while s >= target:
        ans = min(ans or right - left + 2, right - left + 1)
        s -= nums[left]
        left += 1
    return ans
