class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        factors = []
        l, r = 0, len(nums) - 1
        
        while len(factors) != 3:
            if abs(nums[l]) > abs(nums[r]):
                factors.append(nums[l])
                l += 1
            else:
                factors.append(nums[r])
                r -= 1

        product = factors[0] * factors[1]
        
        if product < 0:
            product *= -10**5
        else:
            product *= 10**5

        return product
