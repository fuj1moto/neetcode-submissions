class Solution:
    def strStr(self, haystack: str, needle: str) -> int:

        x = list(needle)

        if needle in haystack:
            return x.index(needle[0])
        else:
            return -1
