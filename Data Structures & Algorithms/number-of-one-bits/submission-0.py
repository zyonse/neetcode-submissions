class Solution:
    def hammingWeight(self, n: int) -> int:
        out = 0
        while n != 0:
            if n & 1:
                out += 1
            n = n >> 1

        return out