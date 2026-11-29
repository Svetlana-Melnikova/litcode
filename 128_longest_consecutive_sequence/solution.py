class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:

        numbers = set(nums)
        mx = 0

        for num in numbers:
            if num - 1 not in numbers:
                s = 1

                while num + s in numbers:
                    s += 1

                mx = max(mx, s)

        return mx




