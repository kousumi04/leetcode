class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:

        #brute force
        # maxi=0
        # zeros=0
        # n=len(nums)
        # for i in range(0, n):
        #     zeros=0
        #     for j in range(i,n):
        #         if nums[j]==0:
        #             zeros+=1
        #         if zeros>k:
        #             break
        #         maxi=max(maxi, j-i+1)
        # return maxi

        #better approach
        l,r=0,0
        maxi,zeros=0,0
        n=len(nums)
        while r<n:
            if nums[r]==0:
                zeros+=1
            while zeros>k:
                if nums[l]==0:
                    zeros-=1
                l+=1
            maxi=max(maxi, r-l+1)
            r+=1    
        return maxi    

