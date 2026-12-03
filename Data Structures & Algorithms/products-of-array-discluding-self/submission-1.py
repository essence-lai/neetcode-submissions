class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        totalProduct = 1
        numZeros = 0
        result =[]
        for num in nums:
            if num == 0:
                numZeros += 1
            else:
                totalProduct *= num
        
        for num in nums:
            if (num == 0 and numZeros != 1) or (num != 0 and numZeros >= 1):
                result.append(0)
            elif num == 0:
                result.append(totalProduct)
            else:
                result.append(int(totalProduct/num))
        return result
                