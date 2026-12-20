# 0242 valid anagram (Easy)
# Idea: create 2 dictionaries then count each how many times each letter is in it. then compare
# Time O(n), Space O(1)


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        mapS = {}
        mapT = {}

        for i in s:
            if i not in mapS:
                mapS[i] = 1
            else:
                mapS[i] += 1
        
        for j in t:
            if j not in mapT:
                mapT[j] = 1
            else:
                mapT[j] += 1
        
        for n in mapS:
            if n not in mapT:
                return False
            if mapT[n] != mapS[n]:
                return False
        
        return True
        
