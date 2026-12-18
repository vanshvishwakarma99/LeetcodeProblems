class Solution(object):
    def climbStairs(self, n):
        """
        :type n: int
        :rtype: int
        """
        if n <= 2:
            return n
        
        two_steps_back = 1  # Ways to reach step 1
        one_step_back = 2   # Ways to reach step 2
        
        for _ in range(3, n + 1):
            current = one_step_back + two_steps_back
            two_steps_back = one_step_back
            one_step_back = current
            
        return one_step_back
        