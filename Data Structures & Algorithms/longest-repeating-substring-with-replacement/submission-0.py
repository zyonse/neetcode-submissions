class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        sol = 0
        window = {}
        for r in range(len(s)):
            # Process new r
            if s[r] in window:
                window[s[r]] += 1
            else:
                window[s[r]] = 1

            # Adjust window size
            while max(window.values()) + k < (r - l + 1):
                print('max:', max(window.values()))
                window[s[l]] -= 1
                l += 1

            sol = max(sol, r - l + 1)

        return sol