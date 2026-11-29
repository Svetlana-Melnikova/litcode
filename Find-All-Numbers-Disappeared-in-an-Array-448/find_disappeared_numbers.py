class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:
        for num in nums:
            index = abs(num) - 1
            if nums[index] > 0:
                nums[index] = -nums[index]

        missing = []

        for index, num in enumerate(nums):
            if num > 0:
                missing.append(index + 1)

        return missing