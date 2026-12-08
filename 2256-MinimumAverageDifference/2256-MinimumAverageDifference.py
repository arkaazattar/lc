class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        min_avg_dif = float("inf")
        best_idx = -1

        n = len(nums)
        left_sum = 0
        right_sum = sum(nums)

        for i in range(len(nums)):
            left_sum += nums[i]
            right_sum -= nums[i]
            
            divisor = n - i - 1
            
            left_avg = left_sum // (i + 1)
            right_avg = right_sum // divisor if divisor != 0 else 0

            avg_dif = abs(left_avg - right_avg)

            if avg_dif < min_avg_dif:
                min_avg_dif = avg_dif
                best_idx = i
        
        return best_idx
