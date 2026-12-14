class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        matching_open = {")": "(", "]": "[", "}": "{"}
        for char in s:
            if char in "([{":
                stack.append(char)
            else:
                if not stack:
                    return False
                if stack[-1] != matching_open[char]:
                    return False
                stack.pop()
        return not stack
s = "{[(])}"
print(Solution().isValid(s))