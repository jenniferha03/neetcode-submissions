class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        ans = []
        if len(strs) <= 1:
            ans += [strs]
            return ans
        #["act", "cat", "hat"] [actt, atcc, aact, atct]
        valid_strs = [0]*len(strs) #0 is false means unchecked
        for i in range(len(strs)):
            if valid_strs[i] == 0:
                dummy = [strs[i]]
                for j in range(i+1, len(strs)):
                    if valid_strs[j] == 0:
                        valid = self.isValidAnagram(strs[i], strs[j])
                        if valid:
                            dummy += [strs[j]]
                            valid_strs[j] = 1
                valid_strs[i] = 1
                ans.append(dummy)
        print(ans)
        return ans

    def isValidAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        strHash = {}
        for chr in s:
            if chr not in strHash:
                strHash[chr] = 1
            else:
                strHash[chr] += 1
        for chr in t:
            if chr not in strHash or strHash[chr] <= 0:
                return False
            else:
                strHash[chr] -= 1
        return True