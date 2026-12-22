class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        rsp = 0

        heap = [(index, char) for char, index in count.items()]
        heapq.heapify(heap)

        while len(heap) > k:
            val = heapq.heappop(heap)
            rsp += val[0]

        return rsp
