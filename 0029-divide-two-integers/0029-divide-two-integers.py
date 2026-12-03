class Solution(object):
    def divide(self, dividend, divisor):
        """
        :type dividend: int
        :type divisor: int
        :rtype: int
        """
        if dividend == -2147483648 and divisor == -1:
            return 2147483647
        
        negative = (dividend < 0) != (divisor < 0)
        a, b = abs(dividend), abs(divisor)
        quotient = 0
        
        while a >= b:
            temp = b
            multiple = 1
            while a >= temp + temp:
                temp += temp
                multiple += multiple
            
            a -= temp
            quotient += multiple
            
        return -quotient if negative else quotient        