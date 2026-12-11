class Solution:
    def addDigits(self, num: int) -> int:
        while num >= 10:          # Repeat until a single digit remains
            q = list(str(num))    # Convert int -> str -> list of digit chars
            total = 0             # Avoid naming a variable 'sum' (built-in function)
            for digit in q:
                total += int(digit)
            num = total
        return num
