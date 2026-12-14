# count 这个字符串也可以用。sorted 字符串字典也可以用 in 什么的都可以用
# 能提前百分之百判断的，就先判断一下提高效率
#         if len(t)!=len(s):
#             return False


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




# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         if sorted(s)== sorted(t):
#             return True
#         return False


# class Solution:
#     def isAnagram(self, s: str, t: str) -> bool:
#         if len(t)!=len(s):
#             return False
#         temp={}
#         temp2={}
#         for i in range(len(s)):
#             temp[t[i]] = temp.get(t[i],0)+1
#             temp2[s[i]] = temp2.get(s[i],0)+1
#         if temp2 == temp:
#             return True

#         return False


from collections import defaultdict

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False

        countS = defaultdict(int)
        countT = defaultdict(int)

        for i in range(len(s)):
            countS[s[i]] += 1
            countT[t[i]] += 1

        return countS == countT

