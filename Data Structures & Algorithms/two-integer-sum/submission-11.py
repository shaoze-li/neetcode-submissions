#j = len(temp)-1 索引最后一个元素需要-1
# j -= 1
# temp = sorted([num, i]for i, num in enumerate(nums))
# [expression for item in iterable] 建一个新的列表的时候这么用
# [x for x in nums if x > 3] 还可以加入筛选条件
# temp = {num: i for i, num in enumerate(nums)} 列表字典都可以用

# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         for i in range(len(nums)):
#             for j in range(i+1,len(nums)):
#                 if nums[i]+ nums[j] == target:
#                     return [i,j]


# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         temp = sorted([num, i]for i, num in enumerate(nums))
#         i = 0 
#         j = len(temp)-1
#         while i < j:
#             if temp[i][0] + temp[j][0] > target:
#                 j=j-1
#             elif temp[i][0] + temp[j][0] <target:
#                 i=i+1
#             elif temp[i][0] + temp[j][0] == target:
#                 return sorted([temp[i][1], temp[j][1]])


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        temp = {num: i for i, num in enumerate(nums)}

        for i, num in enumerate(nums):
            diff = target - num

            if diff in temp and temp[diff] != i:
                return sorted([i, temp[diff]])




