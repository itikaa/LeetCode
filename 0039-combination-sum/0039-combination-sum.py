class Solution(object):
    def combinationSum(self, candidates, target):
        """
        :type candidates: List[int]
        :type target: int
        :rtype: List[List[int]]
        """
        n=len(candidates)
        temp=[]
        ans=[]
        self.perform(0,ans,target,candidates,temp)
        return ans
    def perform(self,idx,ans,target,candidates,temp):
        if target==0:
            ans.append(temp[:])
            return
        if idx==len(candidates) or target<0:
            return
        if candidates[idx]<=target:
            #pick
            temp.append(candidates[idx])
            self.perform(idx,ans,target-candidates[idx],candidates,temp)
        #not pick
            temp.pop()
        self.perform(idx+1,ans,target,candidates,temp)

            
        


        