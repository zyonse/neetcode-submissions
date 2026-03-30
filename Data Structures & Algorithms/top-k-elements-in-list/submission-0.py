class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        list = [[] for i in range(len(nums) + 1)]

        for num in nums:
            map[num] = 1 + map.get(num, 0)

        print(map)

        for num, count in map.items():
            list[count].append(num)

        ret = []
        iter = len(nums)
        while len(ret) < k:
            print(iter)
            if list[iter]:
                ret.append(list[iter].pop())
            else:
                iter -= 1

        return ret