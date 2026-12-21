class Solution:
    def maxProduct(self, n: int) -> int:
        largest, second_largest = 0, 0
        for d in str(n):
            digit = int(d)
            
            if digit >= largest:
                second_largest = largest
                largest = digit
            elif digit > second_largest:
                second_largest = digit
        
        return largest * second_largest
