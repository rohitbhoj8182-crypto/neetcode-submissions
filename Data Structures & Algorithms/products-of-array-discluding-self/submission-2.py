class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # calculate size of n 
        n = len(nums) -1 

        #prefix sum calculate
        prefix = 1
        ans = [1] * (n+1)

        for i in range(n+1) :
            
            ans[i] = prefix
            prefix *= nums[i]

        #suffix
        suffix = 1
        for i in range(n,-1,-1):
            ans[i] *= suffix
            suffix *= nums[i]

        return ans