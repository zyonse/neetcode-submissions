class Solution:
    def minWindow(self, s: str, t: str) -> str:
        def validSubstring(vals, solCount):
            for key, val in vals.items():
                if val < solCount[key]:
                    return False
                
            return True


        sol = ""
        l = 0
        vals = {}
        solCount = {}
        minSize = len(s)
        solL = None
        solR = None

        for val in t:
            vals[val] = 0
            if val in solCount:
                solCount[val] += 1
            else:
                solCount[val] = 1

        
        for r in range(len(s)):
            # Process new r
            if s[r] in vals:
                vals[s[r]] += 1

            while validSubstring(vals, solCount):
                if s[l] in vals:
                    vals[s[l]] -= 1
                l += 1
                if r - l < minSize:
                    minSize = r - l
                    solL = l
                    solR = r

        if solL == None:
            return ""

        return s[solL - 1:solR + 1]

