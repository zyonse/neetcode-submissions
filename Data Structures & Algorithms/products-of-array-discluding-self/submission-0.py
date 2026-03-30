class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1] * n
        postfix = [1] * n
        for i in range(len(nums)):
            # Calculate prefix
            for val in nums[:i + 1]:
                prefix[i] *= val

            # Calculate postfix
            for val in nums[i:]:
                postfix[i] *= val

        print(prefix)
        print(postfix)
            
        sol = [0] * n
        sol[0] = postfix[1]
        sol[n - 1] = prefix[n - 2]
        for i in range(1, len(nums) - 1):
            sol[i] = postfix[i + 1] * prefix[i - 1]
            
        return sol
