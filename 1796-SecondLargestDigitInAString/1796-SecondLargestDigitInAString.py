class Solution:
    def secondHighest(self, s: str) -> int:
        largest, second_largest = -1, -1

        for ch in s:
            if ch.isdigit():
                digit = int(ch)
                if digit > largest:
                    second_largest = largest
                    largest = digit
                elif digit > second_largest and digit is not largest:
                    second_largest = digit 
        
        return second_largest if largest != second_largest else -1
