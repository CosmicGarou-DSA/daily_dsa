class Solution:
    def addSpaces(self, s: str, spaces: List[int]) -> str:
        m = s.split()
        ss=[]
        l=0
        for x in spaces:
           r = x
           ss.append(s[l:r]+" ")
           l = r
        ss.append(s[r:])
        return "".join(ss)