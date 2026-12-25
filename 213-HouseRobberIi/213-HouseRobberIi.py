class Solution:
    def rob(self, nums: list[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        elif len(nums) == 2:
            return max(nums)
        
        prev1, cur1, = nums[0], max(nums[0], nums[1])
        prev2, cur2 = nums[1], max(nums[1], nums[2])

        for i in range(2, len(nums) - 1):
            prev1, cur1 = cur1, max(cur1, prev1 + nums[i])
        
        for i in range(3, len(nums)):
            prev2, cur2 = cur2, max(cur2, prev2 + nums[i])
        
        return max(cur1, cur2)
