class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        if len(s) == 1:
            return 1

        l = 0
        r = 1
        maxLen = 0
        hashSet = set(s[0])

        while r < len(s):
            if s[r] not in hashSet:
                hashSet.add(s[r])
                maxLen = max(maxLen, r - l)
            else:
                while s[r] in hashSet:
                    hashSet.remove(s[l])
                    l += 1
                hashSet.add(s[r])
            r += 1
        return maxLen + 1