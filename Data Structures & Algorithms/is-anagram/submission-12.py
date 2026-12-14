# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         if len(set(t))!=len(set(s)):
#             return False
#         for i in range(len(t)):
#             if t.count(t[i])!=s.count(t[i]):
#                 return False
#         return True

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t)!=len(s):
            return False
        for i in range(len(t)):
            if t.count(t[i])!=s.count(t[i]):
                return False
        return True