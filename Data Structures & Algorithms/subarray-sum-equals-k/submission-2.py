class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        mp = {0:1}
        prefix = 0
        count = 0 
        for num in nums : # O (N)
            prefix += num # O (N)
            if prefix - k in mp : # O (N)
                count += mp[prefix-k]
            mp[prefix] = mp.get(prefix,0)+1 # O (N)
        # sc - O (N)
        return count