class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [0]*len(nums)
        presum = 1
        for i in range(len(nums)):
            if i == 0:
                res[i] = presum
            
            else:
                presum *= nums[i-1]
                res[i] = presum
        postsum = 1
        for i in range(len(nums)-1, -1, -1):
            if i == len(nums)-1:
                res[i] *= postsum
            else:
                postsum *= nums[i+1]
                res[i] *= postsum
        return res
