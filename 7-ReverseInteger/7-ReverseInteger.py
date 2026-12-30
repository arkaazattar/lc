class Solution:
    def reverse(self, x: int) -> int:
        negative = False
        if x < 0:
            negative = True
        rsp = 0
        x = abs(x)

        while x:
            num = x % 10
            x //= 10
            if rsp > (2**31 - 1 - num) // 10:
                return 0

            rsp = rsp * 10 + num

        if rsp > 2**31 - 1 or rsp < -2**31:
            return 0
        
        
        return rsp if not negative else -rsp
