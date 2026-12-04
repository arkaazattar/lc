class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        best_l, best_r = -1, -1 
        needed_chars = {}
        
        for ch in t:
            needed_chars[ch] = needed_chars.get(ch, 0) + 1
        
        window = {}
        have = 0
        need = len(needed_chars)
        l, r = 0, 0

        while r < len(s):
            if s[r] in needed_chars:
                window[s[r]] = window.get(s[r], 0) + 1
                if window[s[r]] == needed_chars[s[r]]:
                    have += 1
            while have == need:
                if best_l == -1 or r - l < best_r - best_l:
                    best_l, best_r = l, r
                if s[l] in needed_chars:
                    window[s[l]] -= 1
                    if window[s[l]] < needed_chars[s[l]]:
                        have -= 1
                l += 1
            r += 1

        return s[best_l:best_r + 1] if (best_l != -1 and best_r != -1) else ""
