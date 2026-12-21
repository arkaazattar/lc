class Solution:
    def restoreString(self, s: str, indices: list[int]) -> str:
        rsp = [""] * len(indices)
        
        for old, new in enumerate(indices):
            rsp[new] = s[old]

        return "".join(rsp)
