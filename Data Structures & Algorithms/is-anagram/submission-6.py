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
                if char not in strHash:
                    return False
                else:
                    if strHash[char] > 0:
                        strHash[char] -= 1
                    else:
                        return False
        return True