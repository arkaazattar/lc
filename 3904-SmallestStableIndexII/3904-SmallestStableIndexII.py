class Solution:
    def firstStableIndex(self, nums: list[int], k: int) -> int:
        n = len(nums)
        min_seen = [float("inf")] * (n + 1)
        max_seen = 0

        for i in range(len(nums) - 1, -1, -1):
            min_seen[i] = min(min_seen[i + 1], nums[i])

        for i in range(len(nums)):
            if nums[i] > max_seen:
                max_seen = nums[i]
            
            score = max_seen - min_seen[i]

            if score <= k:
                return i
       
        return -1
