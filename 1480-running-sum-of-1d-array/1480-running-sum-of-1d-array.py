class Solution:
    def runningSum(self, nums: list[int]) -> list[int]:
        curr=0
        lst=[]
        for i in nums:
            curr+=i
            lst.append(curr)

        return lst

        