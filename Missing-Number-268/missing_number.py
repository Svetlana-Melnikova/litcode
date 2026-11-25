class Solution:
    def missingNumber(self, nums: list[int]) -> int:

        n = len(nums)

        return (n * (n + 1)) // 2 - sum(i for i in nums)


