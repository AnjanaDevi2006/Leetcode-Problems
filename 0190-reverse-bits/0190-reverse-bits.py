class Solution:
    def reverseBits(self, n: int) -> int:
        bits = bin(n)[:1:-1]
        result = 0
        for i in range(len(bits)):
            result += int(bits[i]) << (31 - i)
        return result