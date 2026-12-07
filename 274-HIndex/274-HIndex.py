class Solution:
    def hIndex(self, citations: list[int]) -> int:
        n = len(citations)
        buckets = {i : 0 for i in range(n + 1)}
        for citation in citations:
            if citation > n:
                citation = n
            buckets[citation] = buckets.get(citation, 0) + 1
        
        total = 0
        for h in range(n, -1, -1):
            total += buckets[h]
            if total >= h:
                return h
