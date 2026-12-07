class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        buckets = 0
        i = 0
        n = len(hamsters)
        
        while i < n:
            if hamsters[i] == 'H':

                if i + 1 < n and hamsters[i + 1] == '.':
                    buckets += 1
                    i += 3  
                    continue

                elif i - 1 >= 0 and hamsters[i - 1] == '.':
                    buckets += 1
                # Trapped on both sides
                else:
                    return -1
            i += 1
            
        return buckets