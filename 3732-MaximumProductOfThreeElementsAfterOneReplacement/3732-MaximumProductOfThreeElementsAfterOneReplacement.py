class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        largest, second_largest = 0, 0
        
        for num in nums:
            num = abs(num)
            if num >= largest:
                second_largest = largest
                largest = num
            elif num > second_largest:
                second_largest = num

        product = largest * second_largest
        
        return largest * second_largest * 10**5
