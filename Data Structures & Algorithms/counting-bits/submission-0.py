class Solution:
    def countBits(self, n: int) -> List[int]:
        out = [0 for i in range(n + 1)]
        for i in range(n + 1):
            idx = i
            while i != 0:
                if i & 1:
                    out[idx] += 1
                i = i >> 1

        return out