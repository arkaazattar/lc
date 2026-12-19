class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        s_ptr = 0

        for word in words:
            for i in range(len(word)):
                if s_ptr == len(s) or s[s_ptr] != word[i]:
                    return False
                s_ptr += 1
            if s_ptr == len(s):
                return True
        
        return False
