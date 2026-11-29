class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        count = 0
        d = {")": "(", "}": "{", "]": "["}
        s = [i for i in s]

        for i in range(len(s)):
            if s[i] in "({[":
                stack.append(s[i])
                count += 1
            elif s[i] in ")}]":
                if not stack or d[s[i]] != stack[count - 1]:
                    return False
                stack.pop()
                count -= 1

        return len(stack) == 0



