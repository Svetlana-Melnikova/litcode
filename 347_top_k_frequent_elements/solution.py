class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counts = {}

        for num in nums:
            counts[num] = counts.get(num, 0) + 1

        buckets = [[] for i in range(len(nums) + 1)]

        for num, frequency in counts.items():
            buckets[frequency].append(num)

        result = []

        for frequency in range(len(nums), 0, -1):
            for num in buckets[frequency]:
                result.append(num)

                if len(result) == k:
                    return result

