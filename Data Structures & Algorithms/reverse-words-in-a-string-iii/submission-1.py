class Solution:
    def reverseWords(self, s: str) -> str:

        m = s.split(" ")
        r = []
        for ch in m:
            r.append(ch[::-1])
        return " ".join(r)