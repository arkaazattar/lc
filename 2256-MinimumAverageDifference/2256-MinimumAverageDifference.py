class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        min_avg_dif = [float("inf"), -1]
        n = len(nums)
        averages_from_left = []
        total = 0
        for i in range(n):
            total += nums[i]
            averages_from_left.append(total // (i + 1))
        
        averages_from_right = []
        total = sum(nums)
        for i in range(n):
            total -= nums[i]
            divisor = n - i - 1
            if n - i - 1 == 0:
                averages_from_right.append(divisor)
                break
            averages_from_right.append(total // (divisor))

        for i in range(n):
            avg_dif = abs(averages_from_left[i] - averages_from_right[i])
            if avg_dif < min_avg_dif[0]:
                min_avg_dif = [avg_dif, i]
       
        return min_avg_dif[1]
