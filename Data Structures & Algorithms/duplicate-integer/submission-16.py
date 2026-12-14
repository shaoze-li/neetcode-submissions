# class Solution:
#     def hasDuplicate(self, nums: List[int]) -> bool:
#         for i in range(len(nums)):
#             for j in range(i+1,len(nums)):
#                 if nums[i]==nums[j]:
#                     return True
#         return False


# class Solution:
#     def hasDuplicate(self, nums: List[int]) -> bool:
#         aa = sorted(nums)
#         for i in range(1,len(aa)):
#             if aa[i] == aa[i-1]:
#                 return True
#         return False


class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        if len(nums)==len(list(set(nums))):
            return False
        return True



                