class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashMap = {}
        for index in range(len(nums)):
            if target - nums[index] in hashMap:
                return [min(hashMap[target - nums[index]], index), max(hashMap[target-nums[index]], index)]
            hashMap[nums[index]] = index
        return [0,0]