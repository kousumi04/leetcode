class Solution:
    def findDuplicate(self, nums: list[int]) -> int:
        nums.sort()
        freq={}
        for i in nums:
            freq[i]=freq.get(i, 0)+1
        for i in nums:
            if freq[i]>1:
                return i