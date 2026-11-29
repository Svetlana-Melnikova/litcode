class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        groups = {}
        first_letter = ord("a")

        for word in strs:
            counts = [0] * 26

            for char in word:
                index = ord(char) - first_letter
                counts[index] += 1

            key = tuple(counts)
            if key not in groups:
                groups[key] = []

            groups[key].append(word)

        return list(groups.values())