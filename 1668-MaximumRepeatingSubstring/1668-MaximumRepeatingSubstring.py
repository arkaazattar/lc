class Solution:
    def maxRepeating(self, sequence: str, word: str) -> int:
        rsp = 1

        while rsp * word in sequence:
            rsp += 1

        return rsp - 1
