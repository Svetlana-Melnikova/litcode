class Solution:
    def findDisappearedNumbers(self, nums: list[int]) -> list[int]:

        len_nums = len(nums)
        present = set(nums)
        ls = []

        for num in range(1, len_nums + 1):
            if num not in present:
                ls.append(num)

        return ls

