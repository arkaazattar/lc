class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        if k > len(arr):
            return ""

        seen = Counter(arr)
        
        ct = 0
        for char, count in seen.items():
            print(char, count)
            if count != 1:
                continue
            ct += 1

            if ct == k:
                return char
        return ""
