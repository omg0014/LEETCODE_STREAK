class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        new=list(set(nums))
        while nums:
            nums.pop()
        for i in new:
            nums.append(i)
            nums.sort()

        