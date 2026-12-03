class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, zeroCount = 1, 0

        for num in nums:
            if num == 0:
                zeroCount += 1
            else:
                prod *= num
        
        if zeroCount > 1:
            return [0] * len(nums)

        res = [0]*len(nums)

        for i, num in enumerate(nums):
            if zeroCount:
                if num:
                    res[i] = 0
                else:
                    res[i] = prod
            else:
                res[i] = prod // num
        return res