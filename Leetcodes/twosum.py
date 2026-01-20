from typing import List

class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen_numbers = {}
        n = len(nums)
        for i in range(n):
            curr_num = nums[i]
            required_num = target - curr_num
            if required_num in seen_numbers:
                return [seen_numbers[required_num], i]
            seen_numbers[curr_num] = i
