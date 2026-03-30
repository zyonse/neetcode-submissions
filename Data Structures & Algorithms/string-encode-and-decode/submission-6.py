class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ''
        for word in strs:
            print(word)
            output = output + str(len(word)) + '#' + word
        return output

    def decode(self, s: str) -> List[str]:
        iter = 0
        sol = []
        while iter != len(s):
            length = s[iter:].split('#')[0]
            iter += len(length) + 1
            length = int(length)
            sol.append(s[iter:iter + length])
            iter += int(length)

        return sol

            
            