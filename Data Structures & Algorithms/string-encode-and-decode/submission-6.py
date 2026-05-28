class Solution:
    def encode(self, strs: List[str]) -> str:
        ans = ''
        for s in strs:
            ans += str(len(s)) + '#' + s
        # print(ans)
        return ans

    def decode(self, s: str) -> List[str]:
        i,j = 0, 0
        ans = []
        while j < len(s):
            if s[j] == '#':
                lenS = int(s[i:j])
                ans.append(s[j+1:j+lenS+1])
                j = j+lenS+1
                i = j
            j += 1
        # print(ans)
        return ans


        #['Hello World5', 'Rocks']
        #"12#Hello World55#Rocks"
        #                i
        #                j