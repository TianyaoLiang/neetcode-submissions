class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        num_set = {} #num:index
        for i in range(len(nums)):
            needed_number = target - nums[i]
            if needed_number in num_set:
                return [num_set.get(needed_number), i]
            num_set[nums[i]] = i
        return num_set