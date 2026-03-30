class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        hashset = set(nums)
        max = 0
        for num in nums:
            if num - 1 not in hashset:
                length = 1
                while num + 1 in hashset:
                    length += 1
                    num += 1
                
                if length > max:
                    max = length
        return max