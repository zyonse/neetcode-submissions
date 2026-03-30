class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        list1 = list(s)
        list2 = list(t)
        print(list1, list2)
        return sorted(list1) == sorted(list2)