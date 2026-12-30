from collections import Counter
class Solution:
    def dividePlayers(self, skill: List[int]) -> int:
        n=len(skill)
        teams = n // 2
        total = sum(skill)
        target = total // teams
        chemistry=0
        ht = Counter(skill)

        for x in skill:
            if ht[x] == 0:
                continue
            
            y = target - x

            if ht[y] == 0:
                return -1
            else:
                ht[x] -= 1
                ht[y] -= 1

            chemistry += x * y
        
        return chemistry