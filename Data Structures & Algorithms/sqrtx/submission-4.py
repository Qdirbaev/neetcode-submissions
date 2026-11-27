class Solution:
    def mySqrt(self, x: int) -> int:
        # 1, 2, 3 ... if x < n*n
        n = 0
        while 1:
            if n**2 <= x < (n+1)**2:
                return n
            n+=1