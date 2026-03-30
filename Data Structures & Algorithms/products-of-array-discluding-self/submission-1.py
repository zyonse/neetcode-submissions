class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prefix = [1] * n
        postfix = [1] * n
        currprefix = 1
        for i in range(n):
            # Calculate prefix
            currprefix *= nums[i]
            prefix[i] = currprefix

        currpostfix = 1
        for i in range(n - 1, 0, -1):
            # Calculate postfix
            currpostfix *= nums[i]
            postfix[i] = currpostfix

        print(prefix)
        print(postfix)
            
        sol = [0] * n
        sol[0] = postfix[1]
        sol[n - 1] = prefix[n - 2]
        for i in range(1, len(nums) - 1):
            sol[i] = postfix[i + 1] * prefix[i - 1]
            
        return sol
