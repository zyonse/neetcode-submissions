class Solution:
    def search(self, nums: List[int], target: int) -> int:
        def recursiveSearch(l, r):
            print(l, r)
            if r - l <= 0 and nums[l] != target:
                return -1

            mid = (r - l) // 2 + l

            if nums[mid] > target:
                if nums[l] < target:
                    # num on left
                    return recursiveSearch(l, mid - 1)

                elif nums[l] > target:
                    if nums[l] > nums[mid]:
                        # num on left
                        return recursiveSearch(l, mid - 1)

                    else:
                        # num on right
                        return recursiveSearch(mid + 1, r)

                elif nums[l] == target:
                    return l

            if nums[mid] < target:
                if nums[r] < target:
                    if nums[r] < nums[mid]:
                        # num on right
                        return recursiveSearch(mid + 1, r)

                    else:
                        # num on left
                        return recursiveSearch(l, mid - 1)

                elif nums[r] > target:
                    # num on right
                    return recursiveSearch(mid + 1, r)

                elif nums[r] == target:
                    return r

            if nums[mid] == target:
                return mid

        l = 0
        r = len(nums) - 1

        return recursiveSearch(l, r)
