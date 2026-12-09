class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        total = sum(nums)
        rsp = 0
        running_sum = 0
        prev_totals = {0: 1}
        for i in range(len(nums)):
            running_sum += nums[i]
            complement = running_sum - k
            if complement in prev_totals:
                rsp += prev_totals.get(complement, 0)
            prev_totals[running_sum] = prev_totals.get(running_sum, 0) + 1
        
        return rsp
