class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        needed_dict = {} # val:index

        for i in range(len(nums)):
            residual = target - nums[i]
            if residual not in needed_dict:
                needed_dict[nums[i]] = i
            else:
                return [needed_dict.get(residual),i]

            
