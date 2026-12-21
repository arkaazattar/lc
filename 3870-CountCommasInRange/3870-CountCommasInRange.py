class Solution:
    def countCommas(self, n: int) -> int:
        threshold = 1000
        rsp = 0
        while threshold <= n:
            rsp +=  n  - threshold + 1
            threshold *= 1000
        
        return rsp
