# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         if len(set(t))!=len(set(s)):
#             return False
#         for i in range(len(t)):
#             if t.count(t[i])!=s.count(t[i]):
#                 return False
#         return True

# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         if len(t)!=len(s):
#             return False
#         for i in range(len(t)):
#             if t.count(t[i])!=s.count(t[i]):
#                 return False
#         return True

# count 这个字符串也可以用。sorted 字符串字典也可以用 in 什么的都可以用

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if sorted(s)== sorted(t):
            return True
        return False

