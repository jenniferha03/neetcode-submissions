class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_hash = {}
        for num in nums:
            if num not in nums_hash:
                nums_hash[num] = 1
            else:
                return True
        return False