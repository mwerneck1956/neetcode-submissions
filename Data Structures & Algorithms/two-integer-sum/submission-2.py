class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        visited_numbers = dict()

        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in visited_numbers:
                return [visited_numbers[complement] , i]
            visited_numbers[nums[i]] = i
            
        