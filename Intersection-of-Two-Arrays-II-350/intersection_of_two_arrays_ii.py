class Solution:
    def intersect(self, nums1: list[int], nums2: list[int]) -> list[int]:
        nums = []
        counts = {}

        for num in nums2:
            counts[num] = counts.get(num, 0) + 1

        for i in nums1:
            if counts.get(i, 0) > 0:
                nums.append(i)
                counts[i] -= 1

        return nums

