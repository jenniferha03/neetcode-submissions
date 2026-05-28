class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        strHash = {}
        for char in s:
            if char not in strHash:
                strHash[char] = 1
            else:
                strHash[char] += 1
        for char in t:
                if char not in strHash or strHash[char] <= 0:
                    return False
                else:
                    strHash[char] -= 1
        return True