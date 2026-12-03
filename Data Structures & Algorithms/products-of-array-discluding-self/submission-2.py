class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totalProduct, numZeros = 1, 0

        for num in nums:
            if num:
                totalProduct *= num
            else:
                numZeros +=1
        if numZeros > 1:
            return [0]*len(nums)
        
        res = [0]*len(nums)

        for i, num in enumerate(nums):
            if numZeros:
                if num:
                    res[i] = 0
                else:
                    res[i] = totalProduct
            else:
                res[i] = totalProduct // num
        return res