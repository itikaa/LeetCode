class Solution(object):
    def findTargetSumWays(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        dp={}
        return self.check(0,nums,target,0,dp)
        
    def check (self,sum,nums,target,idx,dp):
        if(idx==len(nums)):
            if sum==target:
                return 1
            else:
                return 0
        if (idx,sum) in dp:
            return dp[(idx,sum)]
        #pick
        pick=self.check(sum+nums[idx],nums,target,idx+1,dp)
        #not pick
        not_pick=self.check(sum-nums[idx],nums,target,idx+1,dp)
        
        dp[(idx,sum)]=pick+not_pick
        return dp[(idx,sum)]
        