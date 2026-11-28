class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prods = []
        p = 1

        for num in nums:
            prods.append(p)
            p *= num

        p = 1

        for i in range(len(nums) - 1, -1, -1):
            prods[i] *= p
            p *= nums[i]

        return prods

