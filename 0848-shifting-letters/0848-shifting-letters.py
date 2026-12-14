class Solution(object):
    def shiftingLetters(self, s, shifts):
        """
        :type s: str
        :type shifts: List[int]
        :rtype: str
        """
        chars = list(s)
        total_shifts = 0
        
        for i in range(len(chars) - 1, -1, -1):
            total_shifts = (total_shifts + shifts[i]) % 26
            shifted_pos = (ord(chars[i]) - ord('a') + total_shifts) % 26
            chars[i] = chr(shifted_pos + ord('a'))
            
        return "".join(chars)
        