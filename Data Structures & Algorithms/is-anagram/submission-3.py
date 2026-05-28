class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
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
                strHash[char] -= 1
        # return True
        # print(strHash)
        for key in strHash:
            if strHash[key] != 0:
                return False
        return True