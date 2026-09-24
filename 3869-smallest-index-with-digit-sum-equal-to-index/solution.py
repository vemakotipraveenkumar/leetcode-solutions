class Solution:
    def smallestIndex(self, nums: List[int]) -> int:
        for index in range(0, len(nums)):
            current_num = nums[index]
            digit_sum = 0
            while current_num > 0:
                digit_sum += current_num % 10   
                current_num = current_num // 10 
            if digit_sum == index:
                return index
        return -1

