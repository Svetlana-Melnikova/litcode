class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        dict_nums: dict[int, int] = {}

        for index, number in enumerate(nums):
            needed = target - number

            if needed in dict_nums:
                return [dict_nums[needed], index]

            dict_nums[number] = index


