class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        sol = {}
        for item in strs:
            arr = [0] * 26
            for letter in item:
                arr[ord(letter) - ord('a')] += 1
            
            if tuple(arr) in sol:
                sol[tuple(arr)].append(item)
            else:
                sol[tuple(arr)] = [item]

        return sol.values()
            