class Solution:
    def mySqrt(self, x: int) -> int:
        # 1, 2, 3 ... if x < n*n
        n = 1
        while 1:
            if x == n*n:
                return n
            elif x < n*n:
                return n-1
            else:
                n+=1