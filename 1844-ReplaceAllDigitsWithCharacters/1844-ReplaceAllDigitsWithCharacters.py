class Solution:
    def replaceDigits(self, s: str) -> str:
        rsp = []

        for i in range(len(s)):
            if s[i] in {"0", "1", "2", "3", "4", "5", "6", "7", "8", "9"}:
                rsp.append(chr(ord(s[i - 1]) + int(s[i])))
            else:
                rsp.append(s[i])
        
        return "".join(rsp)
