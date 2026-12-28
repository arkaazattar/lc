class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        smallest_index = float("inf")
        max_seen = 0
        min_seen_map = {len(nums) : float("inf")}


        for i in range(len(nums) - 1, -1, -1):
            if nums[i] < min_seen_map[i + 1]:
                min_seen_map[i] = nums[i]
            else:
                min_seen_map[i] = min_seen_map[i + 1]

        for i in range(len(nums)):
            if nums[i] > max_seen:
                max_seen = nums[i]
            
            score = max_seen - min_seen_map[i]

            if score <= k and i < smallest_index:
                k = score
                smallest_index = i
            
        return smallest_index if smallest_index < float("inf") else -1
