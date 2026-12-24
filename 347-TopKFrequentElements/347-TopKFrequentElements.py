class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        # num, count
        count = Counter(nums)
        
        count_heap = [(freq, val) for val, freq in count.items()]

        heapq.heapify_max(count_heap)

        rsp = []
        for i in range(k):
            rsp.append(heapq.heappop_max(count_heap)[1])
        
        return rsp
