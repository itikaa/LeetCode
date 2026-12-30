class Solution(object):
    def findSubsequences(self, nums):
        """
        :type nums: List[int]
        :rtype: List[List[int]]
        """
        result=set()
        ans=[]
        self.check(nums,ans,0,result)
        return list(result)

    def check(self,nums,ans,idx,result):
        if len(ans)>=2:
            result.add(tuple(ans))
        if(idx==len(nums)):
            return       
        if (len(ans)==0 or ans[-1]<=nums[idx]):
            ans.append(nums[idx])
            #pick
            self.check(nums,ans,idx+1,result)
            ans.pop()
            #not pick
        self.check(nums,ans,idx+1,result)



        