# class Solution:
#     def twoSum(self, nums: List[int], target: int) -> List[int]:
#         for i in range(len(nums)):
#             for j in range(i+1,len(nums)):
#                 if nums[i]+ nums[j] == target:
#                     return [i,j]


class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        temp = sorted([num, i]for i, num in enumerate(nums))
        i = 0 
        j = len(temp)-1
        while i < j:
            if temp[i][0] + temp[j][0] > target:
                j=j-1
            elif temp[i][0] + temp[j][0] <target:
                i=i+1
            elif temp[i][0] + temp[j][0] == target:
                return sorted([temp[i][1], temp[j][1]])




