class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        nums_hash = {}
        #{1:3, 2:2, 3:1}
        ans = []
        for num in nums:
            if num not in nums_hash:
                nums_hash[num] = 1
            else:
                nums_hash[num] += 1
        while k > 0:
            max_val = -1
            max_key = -1001
            # curr_val = -1
            for key, value in nums_hash.items():
                if value > max_val:
                    max_val = value
                    max_key = key
                # curr_val = max(value, curr_val)
                # max_key = key
            # max_val = max(curr_val, max_val)
            print(max_key, max_val)
            ans.append(max_key)
            nums_hash.pop(max_key)
            k -= 1
        return ans
